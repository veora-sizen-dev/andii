#!/usr/bin/env python3
"""Tests for the Material 3 color engine.

Runs without third-party dependencies:

    python3 tests/test_material_color.py

Parity runs against the bundled fixture produced by scripts/ui_ux/gen_mcu_reference.cjs;
set MCU_REFERENCE_JSON to override it with a fresh official material-color-utilities run.
"""

from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "ui_ux"))

from material_color import (  # noqa: E402
    Hct,
    argb_from_hex,
    build_scheme,
    contrast_ratio,
    hex_from_argb,
    relative_luminance,
)

SPEC = json.loads((ROOT / "assets" / "ui-ux" / "tokens" / "m3-color-spec-2021.json").read_text())


class HctTest(unittest.TestCase):
    def test_round_trip_primary(self):
        argb = argb_from_hex("#6750A4")
        hct = Hct.from_int(argb)
        self.assertAlmostEqual(hct.hue, 298.98, delta=0.5)
        self.assertAlmostEqual(hct.chroma, 47.86, delta=0.5)
        self.assertAlmostEqual(hct.tone, 40.08, delta=0.1)
        round_trip = hct.to_int()
        self.assertLessEqual(
            max(abs((round_trip >> shift & 255) - (argb >> shift & 255)) for shift in (16, 8, 0)), 2
        )

    def test_white_and_black(self):
        self.assertEqual(hex_from_argb(Hct.from_int(argb_from_hex("#FFFFFF")).to_int()), "#FFFFFF")
        self.assertEqual(hex_from_argb(Hct.from_int(argb_from_hex("#000000")).to_int()), "#000000")

    def test_out_of_gamut_reduces_chroma(self):
        # Tone 100 at chroma 36 must collapse to white, like the official solver.
        from material_color import solve_to_int

        self.assertEqual(hex_from_argb(solve_to_int(201.1, 36, 100)), "#FFFFFF")

    def test_contrast_ratio_bounds(self):
        black = argb_from_hex("#000000")
        white = argb_from_hex("#FFFFFF")
        self.assertAlmostEqual(contrast_ratio(black, white), 21.0, places=2)
        self.assertAlmostEqual(relative_luminance(white), 1.0, places=4)


class SchemeTest(unittest.TestCase):
    def test_baseline_purple_light(self):
        scheme = build_scheme(SPEC, argb_from_hex("#6750A4"), is_dark=False)
        self.assertEqual(hex_from_argb(scheme["primary"]), "#65558F")
        self.assertEqual(hex_from_argb(scheme["onPrimary"]), "#FFFFFF")
        self.assertLessEqual(max(abs((scheme["surface"] >> shift & 255) - (argb_from_hex("#FDF7FF") >> shift & 255)) for shift in (16, 8, 0)), 1)

    def test_contrast_monotonic(self):
        seed = argb_from_hex("#00696D")
        low = build_scheme(SPEC, seed, False, -1.0)
        high = build_scheme(SPEC, seed, False, 1.0)
        self.assertGreaterEqual(
            contrast_ratio(high["onPrimaryContainer"], high["primaryContainer"]),
            contrast_ratio(low["onPrimaryContainer"], low["primaryContainer"]),
        )

    def test_default_scheme_meets_wcag_text_pairs(self):
        for seed in ("#6750A4", "#00696D", "#B3261E"):
            for is_dark in (False, True):
                scheme = build_scheme(SPEC, argb_from_hex(seed), is_dark)
                for fg, bg in (
                    ("onPrimary", "primary"),
                    ("onPrimaryContainer", "primaryContainer"),
                    ("onSurface", "surface"),
                    ("onError", "error"),
                    ("onErrorContainer", "errorContainer"),
                ):
                    ratio = contrast_ratio(scheme[fg], scheme[bg])
                    self.assertGreaterEqual(ratio, 4.5, f"{seed} dark={is_dark} {fg}/{bg}={ratio:.2f}")


class ParityTest(unittest.TestCase):
    """Parity check against the official TypeScript implementation (ColorSpec 2021)."""

    def test_parity(self):
        # Bundled fixture: 120 cases (12 seeds x light/dark x 5 contrast levels).
        # Regenerate with scripts/ui_ux/gen_mcu_reference.cjs; override with MCU_REFERENCE_JSON.
        reference_path = Path(
            os.environ.get("MCU_REFERENCE_JSON")
            or Path(__file__).parent / "fixtures" / "mcu_reference.json"
        )
        reference = json.loads(reference_path.read_text())
        worst = 0
        worst_case = None
        for case in reference:
            scheme = build_scheme(SPEC, argb_from_hex(case["seed"]), case["isDark"], case["contrast"])
            for role, expected_hex in case["colors"].items():
                got = scheme[role]
                exp = argb_from_hex(expected_hex)
                diff = max(
                    abs((got >> 16 & 255) - (exp >> 16 & 255)),
                    abs((got >> 8 & 255) - (exp >> 8 & 255)),
                    abs((got & 255) - (exp & 255)),
                )
                if diff > worst:
                    worst, worst_case = diff, (case["seed"], case["isDark"], case["contrast"], role, expected_hex, hex_from_argb(got))
        within_two = sum(
            1
            for case in reference
            for role, expected_hex in case["colors"].items()
            if max(
                abs((build_scheme(SPEC, argb_from_hex(case["seed"]), case["isDark"], case["contrast"])[role] >> shift & 255) - (argb_from_hex(expected_hex) >> shift & 255))
                for shift in (16, 8, 0)
            ) <= 2
        )
        total = sum(len(case["colors"]) for case in reference)
        share = within_two / total
        print(f"parity: worst channel delta {worst} ({worst_case}); within +/-2: {share:.1%} of {total} role colors")
        self.assertLessEqual(worst, 40, f"worst case {worst_case}")
        self.assertGreaterEqual(share, 0.80)


if __name__ == "__main__":
    unittest.main(verbosity=2)
