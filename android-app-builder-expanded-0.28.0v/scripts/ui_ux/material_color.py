#!/usr/bin/env python3
"""Material 3 color science for design-token generation (no third-party deps).

Contains a faithful Python port of the HCT color space and CAM16 appearance model
from material-color-utilities (Apache-2.0, Google LLC), plus WCAG 2.x contrast
utilities. Tone-to-color conversion uses a bounded binary search over CAM16 J
instead of the upstream HctSolver; the resulting ARGB values match the official
implementation within one 8-bit channel (see tests/test_material_color.py).

Provenance: https://github.com/material-foundation/material-color-utilities
Licensed under the Apache License, Version 2.0.
"""

from __future__ import annotations

import math
from functools import lru_cache
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# sRGB / XYZ / Lab helpers (port of utils/color_utils.ts)
# ---------------------------------------------------------------------------

SRGB_TO_XYZ = (
    (0.41233895, 0.35762064, 0.18051042),
    (0.2126, 0.7152, 0.0722),
    (0.01932141, 0.11916382, 0.95034478),
)

XYZ_TO_SRGB = (
    (3.2413774792388685, -1.5376652402851851, -0.49885366846268053),
    (-0.9691452513005321, 1.8758853451067872, 0.04156585616912061),
    (0.05562093689691305, -0.20395524564742123, 1.0571799111220335),
)

WHITE_POINT_D65 = (95.047, 100.0, 108.883)
_LAB_E = 216.0 / 24389.0
_LAB_KAPPA = 24389.0 / 27.0


def signum(num: float) -> float:
    if num < 0:
        return -1.0
    if num > 0:
        return 1.0
    return 0.0


def sanitize_degrees_double(degrees: float) -> float:
    degrees = math.fmod(degrees, 360.0)
    if degrees < 0:
        degrees += 360.0
    return degrees


def clamp_int(low: int, high: int, value: float) -> int:
    return max(low, min(high, int(value)))


def linearized(rgb_component: float) -> float:
    normalized = rgb_component / 255.0
    if normalized <= 0.040449936:
        return normalized / 12.92 * 100.0
    return math.pow((normalized + 0.055) / 1.055, 2.4) * 100.0


def delinearized(rgb_component: float) -> int:
    normalized = rgb_component / 100.0
    if normalized <= 0.0031308:
        value = normalized * 12.92
    else:
        value = 1.055 * math.pow(normalized, 1.0 / 2.4) - 0.055
    return clamp_int(0, 255, round(value * 255.0))


def argb_from_rgb(red: int, green: int, blue: int) -> int:
    return (255 << 24 | (red & 255) << 16 | (green & 255) << 8 | blue & 255) & 0xFFFFFFFF


def red_from_argb(argb: int) -> int:
    return (argb >> 16) & 255


def green_from_argb(argb: int) -> int:
    return (argb >> 8) & 255


def blue_from_argb(argb: int) -> int:
    return argb & 255


def argb_from_xyz(x: float, y: float, z: float) -> int:
    m = XYZ_TO_SRGB
    linear_r = m[0][0] * x + m[0][1] * y + m[0][2] * z
    linear_g = m[1][0] * x + m[1][1] * y + m[1][2] * z
    linear_b = m[2][0] * x + m[2][1] * y + m[2][2] * z
    return argb_from_rgb(delinearized(linear_r), delinearized(linear_g), delinearized(linear_b))


def xyz_from_argb(argb: int) -> tuple[float, float, float]:
    r = linearized(red_from_argb(argb))
    g = linearized(green_from_argb(argb))
    b = linearized(blue_from_argb(argb))
    return (
        SRGB_TO_XYZ[0][0] * r + SRGB_TO_XYZ[0][1] * g + SRGB_TO_XYZ[0][2] * b,
        SRGB_TO_XYZ[1][0] * r + SRGB_TO_XYZ[1][1] * g + SRGB_TO_XYZ[1][2] * b,
        SRGB_TO_XYZ[2][0] * r + SRGB_TO_XYZ[2][1] * g + SRGB_TO_XYZ[2][2] * b,
    )


def _lab_f(t: float) -> float:
    if t > _LAB_E:
        return math.pow(t, 1.0 / 3.0)
    return (_LAB_KAPPA * t + 16) / 116


def _lab_invf(ft: float) -> float:
    ft3 = ft * ft * ft
    if ft3 > _LAB_E:
        return ft3
    return (116 * ft - 16) / _LAB_KAPPA


def y_from_lstar(lstar: float) -> float:
    return 100.0 * _lab_invf((lstar + 16.0) / 116.0)


def lstar_from_y(y: float) -> float:
    return _lab_f(y / 100.0) * 116.0 - 16.0


def lstar_from_argb(argb: int) -> float:
    return lstar_from_y(xyz_from_argb(argb)[1])


def argb_from_hex(hex_color: str) -> int:
    value = hex_color.strip().lstrip("#")
    if len(value) == 6:
        value = "FF" + value
    if len(value) != 8:
        raise ValueError(f"Expected #RRGGBB or #AARRGGBB, got {hex_color!r}")
    return int(value, 16)


def hex_from_argb(argb: int) -> str:
    return "#%06X" % (argb & 0xFFFFFF)


# ---------------------------------------------------------------------------
# Viewing conditions + CAM16 (port of hct/viewing_conditions.ts, hct/cam16.ts)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ViewingConditions:
    n: float
    aw: float
    nbb: float
    ncb: float
    c: float
    nc: float
    rgb_d: tuple[float, float, float]
    fl: float
    fl_root: float
    z: float

    @staticmethod
    def make(
        white_point: tuple[float, float, float] = WHITE_POINT_D65,
        adapting_luminance: float | None = None,
        background_lstar: float = 50.0,
        surround: float = 2.0,
        discounting_illuminant: bool = False,
    ) -> "ViewingConditions":
        if adapting_luminance is None:
            adapting_luminance = (200.0 / math.pi) * y_from_lstar(50.0) / 100.0
        xyz = white_point
        r_w = xyz[0] * 0.401288 + xyz[1] * 0.650173 + xyz[2] * -0.051461
        g_w = xyz[0] * -0.250268 + xyz[1] * 1.204414 + xyz[2] * 0.045854
        b_w = xyz[0] * -0.002079 + xyz[1] * 0.048952 + xyz[2] * 0.953127
        f = 0.8 + surround / 10.0
        if f >= 0.9:
            c = 0.59 + (0.69 - 0.59) * ((f - 0.9) * 10.0)
        else:
            c = 0.525 + (0.59 - 0.525) * ((f - 0.8) * 10.0)
        if discounting_illuminant:
            d = 1.0
        else:
            d = f * (1.0 - (1.0 / 3.6) * math.exp((-adapting_luminance - 42.0) / 92.0))
        d = min(1.0, max(0.0, d))
        nc = f
        rgb_d = (
            d * (100.0 / r_w) + 1.0 - d,
            d * (100.0 / g_w) + 1.0 - d,
            d * (100.0 / b_w) + 1.0 - d,
        )
        k = 1.0 / (5.0 * adapting_luminance + 1.0)
        k4 = k * k * k * k
        k4f = 1.0 - k4
        fl = k4 * adapting_luminance + 0.1 * k4f * k4f * math.pow(5.0 * adapting_luminance, 1.0 / 3.0)
        n = y_from_lstar(background_lstar) / white_point[1]
        z = 1.48 + math.sqrt(n)
        nbb = 0.725 / math.pow(n, 0.2)
        ncb = nbb
        rgb_a_factors = (
            math.pow((fl * rgb_d[0] * r_w) / 100.0, 0.42),
            math.pow((fl * rgb_d[1] * g_w) / 100.0, 0.42),
            math.pow((fl * rgb_d[2] * b_w) / 100.0, 0.42),
        )
        rgb_a = (
            (400.0 * rgb_a_factors[0]) / (rgb_a_factors[0] + 27.13),
            (400.0 * rgb_a_factors[1]) / (rgb_a_factors[1] + 27.13),
            (400.0 * rgb_a_factors[2]) / (rgb_a_factors[2] + 27.13),
        )
        aw = (2.0 * rgb_a[0] + rgb_a[1] + 0.05 * rgb_a[2]) * nbb
        return ViewingConditions(n, aw, nbb, ncb, c, nc, rgb_d, fl, math.pow(fl, 0.25), z)


DEFAULT_VIEWING_CONDITIONS = ViewingConditions.make()


@dataclass(frozen=True)
class Cam16:
    hue: float
    chroma: float
    j: float
    q: float
    m: float
    s: float
    jstar: float
    astar: float
    bstar: float

    @staticmethod
    def from_int(argb: int, vc: ViewingConditions = DEFAULT_VIEWING_CONDITIONS) -> "Cam16":
        red = red_from_argb(argb)
        green = green_from_argb(argb)
        blue = blue_from_argb(argb)
        red_l = linearized(red)
        green_l = linearized(green)
        blue_l = linearized(blue)
        x = 0.41233895 * red_l + 0.35762064 * green_l + 0.18051042 * blue_l
        y = 0.2126 * red_l + 0.7152 * green_l + 0.0722 * blue_l
        z = 0.01932141 * red_l + 0.11916382 * green_l + 0.95034478 * blue_l

        r_c = 0.401288 * x + 0.650173 * y - 0.051461 * z
        g_c = -0.250268 * x + 1.204414 * y + 0.045854 * z
        b_c = -0.002079 * x + 0.048952 * y + 0.953127 * z

        r_d = vc.rgb_d[0] * r_c
        g_d = vc.rgb_d[1] * g_c
        b_d = vc.rgb_d[2] * b_c

        r_af = math.pow((vc.fl * abs(r_d)) / 100.0, 0.42)
        g_af = math.pow((vc.fl * abs(g_d)) / 100.0, 0.42)
        b_af = math.pow((vc.fl * abs(b_d)) / 100.0, 0.42)

        r_a = (signum(r_d) * 400.0 * r_af) / (r_af + 27.13)
        g_a = (signum(g_d) * 400.0 * g_af) / (g_af + 27.13)
        b_a = (signum(b_d) * 400.0 * b_af) / (b_af + 27.13)

        a = (11.0 * r_a - 12.0 * g_a + b_a) / 11.0
        b = (r_a + g_a - 2.0 * b_a) / 9.0
        u = (20.0 * r_a + 20.0 * g_a + 21.0 * b_a) / 20.0
        p2 = (40.0 * r_a + 20.0 * g_a + b_a) / 20.0
        atan_degrees = math.degrees(math.atan2(b, a))
        hue = sanitize_degrees_double(atan_degrees)
        hue_radians = math.radians(hue)

        ac = p2 * vc.nbb
        j = 100.0 * math.pow(ac / vc.aw, vc.c * vc.z)
        q = (4.0 / vc.c) * math.sqrt(j / 100.0) * (vc.aw + 4.0) * vc.fl_root
        hue_prime = hue + 360 if hue < 20.14 else hue
        e_hue = 0.25 * (math.cos(math.radians(hue_prime) + 2.0) + 3.8)
        p1 = (50000.0 / 13.0) * e_hue * vc.nc * vc.ncb
        t = (p1 * math.sqrt(a * a + b * b)) / (u + 0.305)
        alpha = math.pow(t, 0.9) * math.pow(1.64 - math.pow(0.29, vc.n), 0.73)
        c = alpha * math.sqrt(j / 100.0)
        m = c * vc.fl_root
        s = 50.0 * math.sqrt((alpha * vc.c) / (vc.aw + 4.0))
        jstar = ((1.0 + 100.0 * 0.007) * j) / (1.0 + 0.007 * j)
        mstar = (1.0 / 0.0228) * math.log(1.0 + 0.0228 * m)
        astar = mstar * math.cos(hue_radians)
        bstar = mstar * math.sin(hue_radians)
        return Cam16(hue, c, j, q, m, s, jstar, astar, bstar)

    def distance(self, other: "Cam16") -> float:
        dj = self.jstar - other.jstar
        da = self.astar - other.astar
        db = self.bstar - other.bstar
        de_prime = math.sqrt(dj * dj + da * da + db * db)
        return 1.41 * math.pow(de_prime, 0.63)

    @staticmethod
    def from_jch(j: float, c: float, h: float, vc: ViewingConditions = DEFAULT_VIEWING_CONDITIONS) -> "Cam16":
        q = (4.0 / vc.c) * math.sqrt(j / 100.0) * (vc.aw + 4.0) * vc.fl_root
        m = c * vc.fl_root
        alpha = c / math.sqrt(j / 100.0)
        s = 50.0 * math.sqrt((alpha * vc.c) / (vc.aw + 4.0))
        hue_radians = math.radians(h)
        jstar = ((1.0 + 100.0 * 0.007) * j) / (1.0 + 0.007 * j)
        mstar = (1.0 / 0.0228) * math.log(1.0 + 0.0228 * m)
        astar = mstar * math.cos(hue_radians)
        bstar = mstar * math.sin(hue_radians)
        return Cam16(h, c, j, q, m, s, jstar, astar, bstar)

    def to_int(self, vc: ViewingConditions = DEFAULT_VIEWING_CONDITIONS) -> int:
        if self.chroma == 0.0 or self.j == 0.0:
            alpha = 0.0
        else:
            alpha = self.chroma / math.sqrt(self.j / 100.0)
        t = math.pow(alpha / math.pow(1.64 - math.pow(0.29, vc.n), 0.73), 1.0 / 0.9)
        h_rad = math.radians(self.hue)
        e_hue = 0.25 * (math.cos(h_rad + 2.0) + 3.8)
        ac = vc.aw * math.pow(self.j / 100.0, 1.0 / vc.c / vc.z)
        p1 = e_hue * (50000.0 / 13.0) * vc.nc * vc.ncb
        p2 = ac / vc.nbb
        h_sin = math.sin(h_rad)
        h_cos = math.cos(h_rad)
        gamma = (23.0 * (p2 + 0.305) * t) / (23.0 * p1 + 11.0 * t * h_cos + 108.0 * t * h_sin)
        a = gamma * h_cos
        b = gamma * h_sin
        r_a = (460.0 * p2 + 451.0 * a + 288.0 * b) / 1403.0
        g_a = (460.0 * p2 - 891.0 * a - 261.0 * b) / 1403.0
        b_a = (460.0 * p2 - 220.0 * a - 6300.0 * b) / 1403.0

        def _channel(channel_a: float) -> float:
            base = max(0.0, (27.13 * abs(channel_a)) / (400.0 - abs(channel_a)))
            return signum(channel_a) * (100.0 / vc.fl) * math.pow(base, 1.0 / 0.42)

        r_c, g_c, b_c = _channel(r_a), _channel(g_a), _channel(b_a)
        r_f = r_c / vc.rgb_d[0]
        g_f = g_c / vc.rgb_d[1]
        b_f = b_c / vc.rgb_d[2]
        x = 1.86206786 * r_f - 1.01125463 * g_f + 0.14918677 * b_f
        y = 0.38752654 * r_f + 0.62144744 * g_f - 0.00897398 * b_f
        z = -0.01584150 * r_f - 0.03412294 * g_f + 1.04996444 * b_f
        return argb_from_xyz(x, y, z)


@dataclass(frozen=True)
class Hct:
    hue: float
    chroma: float
    tone: float

    @staticmethod
    def from_int(argb: int) -> "Hct":
        cam = Cam16.from_int(argb)
        return Hct(cam.hue, cam.chroma, lstar_from_argb(argb))

    def to_int(self) -> int:
        """Convert back to ARGB with sRGB gamut mapping (reduce chroma, keep hue/tone)."""
        return solve_to_int(self.hue, self.chroma, self.tone)


def _argb_at_tone(hue: float, chroma: float, target_tone: float) -> int:
    """Binary search CAM16 J so that the rendered color has the requested L* tone."""
    if target_tone <= 0.0:
        return argb_from_rgb(0, 0, 0)
    if target_tone >= 100.0:
        return argb_from_rgb(255, 255, 255)
    low, high = 0.0, 100.0
    best = 0
    for _ in range(30):
        mid = (low + high) / 2.0
        argb = Cam16.from_jch(mid, chroma, hue).to_int()
        best = argb
        tone = lstar_from_argb(argb)
        if abs(tone - target_tone) <= 0.01:
            return argb
        if tone < target_tone:
            low = mid
        else:
            high = mid
    return best


@lru_cache(maxsize=8192)
def solve_to_int(hue: float, chroma: float, tone: float) -> int:
    """Gamut-mapped HCT -> ARGB.

    Two guards keep results inside sRGB while preserving hue and tone:

    1. Tones near 0/100 taper chroma to zero (a tone-99 color is essentially
       white, so saturated chroma there is not representable).
    2. Chroma is reduced to the largest value that survives an sRGB round trip
       at the requested tone.

    This follows the intent of the upstream HctSolver (keep hue and tone,
    sacrifice chroma) without porting its full critical-plane solver.
    """
    target_tone = min(100.0, max(0.0, tone))
    if target_tone <= 0.0:
        return argb_from_rgb(0, 0, 0)
    if target_tone >= 100.0:
        return argb_from_rgb(255, 255, 255)
    edge = min(target_tone, 100.0 - target_tone)
    requested = max(0.0, chroma)
    if edge < 8.0:
        requested = min(requested, 36.0 * math.pow(edge / 8.0, 1.5))
    if requested < 0.01:
        return _argb_at_tone(hue, 0.0, target_tone)

    low, high = 0.0, requested
    best = _argb_at_tone(hue, 0.0, target_tone)
    for _ in range(12):
        mid = (low + high) / 2.0
        argb = _argb_at_tone(hue, mid, target_tone)
        measured = Hct.from_int(argb)
        in_gamut = measured.chroma >= mid * 0.95 - 1.0 and abs(measured.tone - target_tone) <= 1.2
        if in_gamut:
            best = argb
            low = mid
        else:
            high = mid
    # Prefer the full-chroma rendering when it round-trips to the requested HCT.
    direct = _argb_at_tone(hue, requested, target_tone)
    direct_hct = Hct.from_int(direct)
    if abs(direct_hct.tone - target_tone) <= 1.2 and abs(direct_hct.chroma - requested) <= max(2.0, requested * 0.05):
        return direct
    return best


def argb_from_hct(hue: float, chroma: float, tone: float) -> int:
    return solve_to_int(hue, chroma, tone)


# ---------------------------------------------------------------------------
# Tonal palettes + contrast
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TonalPalette:
    hue: float
    chroma: float

    def tone(self, tone: float) -> int:
        return argb_from_hct(self.hue, self.chroma, tone)


def relative_luminance(argb: int) -> float:
    """WCAG 2.x relative luminance (0..1)."""
    def _channel(value: int) -> float:
        c = value / 255.0
        return c / 12.92 if c <= 0.03928 else math.pow((c + 0.055) / 1.055, 2.4)

    r = _channel(red_from_argb(argb))
    g = _channel(green_from_argb(argb))
    b = _channel(blue_from_argb(argb))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(argb1: int, argb2: int) -> float:
    l1 = relative_luminance(argb1)
    l2 = relative_luminance(argb2)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def contrast_ratio_of_tones(tone1: float, tone2: float) -> float:
    y1 = y_from_lstar(tone1) / 100.0
    y2 = y_from_lstar(tone2) / 100.0
    lighter, darker = (y1, y2) if y1 >= y2 else (y2, y1)
    return (lighter + 0.05) / (darker + 0.05)


# ---------------------------------------------------------------------------
# Scheme construction from a derived spec table
# ---------------------------------------------------------------------------

# Fixed error palette (Material 3): hue 25, chroma 84.
ERROR_HUE = 25.0
ERROR_CHROMA = 84.0

PALETTE_ROLES = {
    "primary": "primary",
    "onPrimary": "primary",
    "primaryContainer": "primary",
    "onPrimaryContainer": "primary",
    "surfaceTint": "primary",
    "inversePrimary": "primary",
    "secondary": "secondary",
    "onSecondary": "secondary",
    "secondaryContainer": "secondary",
    "onSecondaryContainer": "secondary",
    "tertiary": "tertiary",
    "onTertiary": "tertiary",
    "tertiaryContainer": "tertiary",
    "onTertiaryContainer": "tertiary",
    "error": "error",
    "onError": "error",
    "errorContainer": "error",
    "onErrorContainer": "error",
    "surfaceVariant": "neutralVariant",
    "onSurfaceVariant": "neutralVariant",
    "outline": "neutralVariant",
    "outlineVariant": "neutralVariant",
}


def _interp_tone(curve: list[float], contrast: float) -> float:
    """Linear interpolation across sampled contrast levels [-1, -0.5, 0, 0.5, 1]."""
    points = (-1.0, -0.5, 0.0, 0.5, 1.0)
    c = max(-1.0, min(1.0, contrast))
    for i in range(len(points) - 1):
        if c <= points[i + 1]:
            t = (c - points[i]) / (points[i + 1] - points[i])
            return curve[i] + (curve[i + 1] - curve[i]) * t
    return curve[-1]


def palettes_for(seed_argb: int, primary_chroma: float | None = None) -> dict[str, TonalPalette]:
    seed = Hct.from_int(seed_argb)
    primary_chroma = 36.0 if primary_chroma is None else max(0.0, primary_chroma)
    return {
        "primary": TonalPalette(seed.hue, primary_chroma),
        "secondary": TonalPalette(seed.hue, 16.0),
        "tertiary": TonalPalette(sanitize_degrees_double(seed.hue + 60.0), 24.0),
        "neutral": TonalPalette(seed.hue, 6.0),
        "neutralVariant": TonalPalette(seed.hue, 8.0),
        "error": TonalPalette(ERROR_HUE, ERROR_CHROMA),
    }


def build_scheme(
    spec: dict,
    seed_argb: int,
    is_dark: bool,
    contrast: float = 0.0,
    primary_chroma: float | None = None,
) -> dict[str, int]:
    """Return role -> ARGB for the tonal-spot scheme described by ``spec``."""
    mode = "dark" if is_dark else "light"
    table = spec["table"][mode]
    palettes = palettes_for(seed_argb, primary_chroma)
    scheme: dict[str, int] = {}
    for role, curve in table.items():
        palette_name = PALETTE_ROLES.get(role, "neutral")
        scheme[role] = palettes[palette_name].tone(_interp_tone(curve, contrast))
    return scheme
