"""Command line: jobshop-ssp demo | build | validate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from jobshop_ssp import __version__
from jobshop_ssp.build import build_profile, build_ssp, load_catalog, summary, validate


def write(out: Path, catalog_path: Path | None) -> tuple[Path, Path]:
    catalog = load_catalog(catalog_path)
    out.mkdir(parents=True, exist_ok=True)
    ssp_path, profile_path = out / "ssp.json", out / "profile.json"
    ssp_path.write_text(json.dumps(build_ssp(catalog), indent=2) + "\n")
    profile_path.write_text(json.dumps(build_profile(), indent=2) + "\n")
    return ssp_path, profile_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="jobshop-ssp")
    parser.add_argument("--version", action="version", version=f"jobshop-ssp {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("demo", "build"):
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, default=Path("ssp"))
        p.add_argument("--catalog", type=Path, help="catalog JSON; default: the bundled copy")
    v = sub.add_parser("validate")
    v.add_argument("ssp", type=Path)
    v.add_argument("profile", type=Path)
    args = parser.parse_args(argv)

    if args.command == "validate":
        validate(args.ssp, args.profile)
        print("Valid OSCAL according to compliance-trestle.")
        return 0
    ssp_path, profile_path = write(args.out, args.catalog)
    validate(ssp_path, profile_path)
    print(f"Wrote {ssp_path} and {profile_path}; both validate with compliance-trestle.")
    if args.command == "demo":
        catalog = load_catalog(args.catalog)
        ssp = json.loads(ssp_path.read_text())
        print(f"{'Family':<40}{'impl.':>6}{'partial':>9}{'planned':>9}")
        total = {"implemented": 0, "partial": 0, "planned": 0}
        for family, c in summary(ssp, catalog):
            print(f"{family:<40}{c['implemented']:>6}{c['partial']:>9}{c['planned']:>9}")
            for k in total:
                total[k] += c[k]
        print(
            f"{'All 97 requirements':<40}{total['implemented']:>6}{total['partial']:>9}"
            f"{total['planned']:>9}"
        )
        print("MODEL data: the shop and every statement are invented.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
