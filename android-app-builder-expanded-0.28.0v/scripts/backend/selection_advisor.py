#!/usr/bin/env python3
"""Score backend options against a short product/team questionnaire.

This is a decision aid, not an oracle. It makes trade-offs explicit and refuses to
recommend combining two BaaS platforms or two identity providers.

Usage:
    python3 selection_advisor.py --relational 5 --custom-workflows 4 --sso 1 \
      --sql-skills 4 --team-ops 3 --time-to-market 2
    python3 selection_advisor.py --input answers.json --json
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass

OPTIONS = ["appwrite", "supabase", "nestjs", "nestjs_keycloak"]


@dataclass
class Answers:
    relational: int = 3          # 1 document-ish .. 5 deeply relational
    custom_workflows: int = 3    # 1 CRUD .. 5 complex workflows
    sso: int = 1                 # 1 none .. 5 enterprise SSO/SAML
    mfa: int = 1                 # 1 none .. 5 mandatory MFA/passkeys
    realtime: int = 2            # 1 none .. 5 core realtime
    serverless: int = 2          # 1 none .. 5 many functions/jobs
    strict_isolation: int = 1    # 1 shared rows .. 5 physical isolation
    team_ops: int = 3            # 1 no ops capacity .. 5 strong ops
    time_to_market: int = 3      # 1 can wait .. 5 must ship now
    sql_skills: int = 3          # 1 no SQL .. 5 strong SQL
    budget: int = 3              # 1 tight .. 5 flexible

    def validate(self) -> None:
        for field, value in asdict(self).items():
            if not isinstance(value, int) or not 1 <= value <= 5:
                raise ValueError(f"{field} must be an integer 1..5")


def score(option: str, a: Answers) -> tuple[int, list[str]]:
    why: list[str] = []
    if option == "appwrite":
        s = 50
        s += a.time_to_market * 7
        s += (6 - a.custom_workflows) * 4
        s += (6 - a.relational) * 4
        s += (6 - a.team_ops) * 3
        s += a.serverless * 2
        s += a.realtime * 2
        s -= a.sso * 6
        s -= a.mfa * 4
        s -= a.strict_isolation * 5
        s -= a.sql_skills * 2
        why.append("fast unified BaaS for CRUD/storage/realtime")
        if a.relational >= 4:
            why.append("relational-heavy product is a poor fit")
        if a.sso >= 3:
            why.append("enterprise SSO/MFA needs an external IdP")
        if a.strict_isolation >= 4:
            why.append("physical tenant isolation is not its default model")
    elif option == "supabase":
        s = 50
        s += a.relational * 7
        s += a.sql_skills * 5
        s += a.time_to_market * 4
        s += a.realtime * 4
        s += a.serverless * 3
        s += (6 - a.custom_workflows) * 3
        s -= a.strict_isolation * 4
        s -= (6 - a.team_ops) * 3
        s -= a.sso * 5
        s -= a.mfa * 3
        why.append("Postgres-first with RLS/realtime/edge functions")
        if a.custom_workflows >= 4:
            why.append("complex domain workflows may outgrow PostgREST/edge functions")
        if a.sso >= 3:
            why.append("SSO requires external OIDC/SAML integration and a second identity layer")
        if a.team_ops <= 2:
            why.append("self-hosting many services needs ops capacity; managed plan may help")
    elif option == "nestjs":
        s = 45
        s += a.custom_workflows * 8
        s += a.relational * 5
        s += a.team_ops * 5
        s += a.sql_skills * 3
        s += a.strict_isolation * 3
        s -= a.time_to_market * 5
        s -= a.sso * 4
        s -= a.mfa * 4
        why.append("custom domain/authz control with explicit modules")
        if a.time_to_market >= 4:
            why.append("slower to first release than a BaaS")
        if a.sso >= 3 or a.mfa >= 4:
            why.append("bring an IdP (Keycloak) instead of writing auth")
        if a.team_ops <= 2:
            why.append("you own runtime, DB, migrations and on-call")
    elif option == "nestjs_keycloak":
        s = 40
        s += a.custom_workflows * 7
        s += a.sso * 8
        s += a.mfa * 6
        s += a.strict_isolation * 4
        s += a.team_ops * 5
        s += a.relational * 4
        s -= a.time_to_market * 6
        why.append("enterprise identity + custom domain/authz")
        if a.sso <= 2 and a.mfa <= 2:
            why.append("Keycloak may be overkill without SSO/MFA requirements")
        if a.team_ops <= 2:
            why.append("JVM/DB/cache operations are significant")
        if a.time_to_market >= 4:
            why.append("longest path to first release")
    else:
        raise ValueError(option)
    return max(0, min(100, s)), why


def advise(a: Answers) -> dict:
    a.validate()
    ranked = sorted(
        ({"option": o, "score": score(o, a)[0], "why": score(o, a)[1]} for o in OPTIONS),
        key=lambda item: item["score"], reverse=True,
    )
    top = ranked[0]
    warnings = []
    if a.sso >= 3 and top["option"] in {"appwrite", "supabase"}:
        warnings.append("SSO/MFA is a strong signal for Keycloak; do not bolt a second IdP on casually.")
    if a.strict_isolation >= 4 and top["option"] in {"appwrite", "supabase"}:
        warnings.append("Strict isolation may require schema/database-per-tenant or a custom backend.")
    if a.relational >= 4 and top["option"] == "appwrite":
        warnings.append("Relational needs conflict with Appwrite's document model; reconsider Supabase/NestJS.")
    if a.custom_workflows >= 4 and top["option"] in {"appwrite", "supabase"}:
        warnings.append("Complex workflows usually need a custom service; keep one system of record.")
    if a.time_to_market >= 4 and top["option"] == "nestjs_keycloak":
        warnings.append("Fast launch and full Keycloak/NestJS may conflict; consider a phased rollout.")
    return {
        "answers": asdict(a),
        "recommendation": top,
        "ranked": ranked,
        "warnings": warnings,
        "rule": "Pick one system of record and one identity owner; do not combine two BaaS or two IdPs.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input", type=__import__("pathlib").Path, help="JSON file with answer keys")
    for field in Answers.__dataclass_fields__:
        parser.add_argument(f"--{field.replace('_', '-')}", type=int, dest=field)
    parser.add_argument("--json", action="store_true", help="emit JSON only")
    args = parser.parse_args(argv)

    values = {}
    if args.input:
        values.update(json.loads(args.input.read_text(encoding="utf-8")))
    for field in Answers.__dataclass_fields__:
        value = getattr(args, field)
        if value is not None:
            values[field] = value
    try:
        result = advise(Answers(**values))
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        top = result["recommendation"]
        print(f"Recommendation: {top['option']} (score {top['score']}/100)")
        for reason in top["why"]:
            print(f"  - {reason}")
        print("Ranking:")
        for item in result["ranked"]:
            print(f"  {item['option']}: {item['score']}")
        for warning in result["warnings"]:
            print(f"WARNING: {warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
