import json
from pathlib import Path

from jobshop_ssp.build import build_ssp, load_catalog, requirements
from jobshop_ssp.cli import main
from jobshop_ssp.statements import STATEMENTS


def test_catalog_has_97_active_requirements_in_17_families() -> None:
    reqs = requirements(load_catalog())
    assert len(reqs) == 97
    assert len({f for f, _, _ in reqs}) == 17


def test_every_requirement_appears_once() -> None:
    catalog = load_catalog()
    ssp = build_ssp(catalog)
    ids = [
        r["control-id"]
        for r in ssp["system-security-plan"]["control-implementation"]["implemented-requirements"]
    ]
    assert len(ids) == len(set(ids)) == 97
    assert set(STATEMENTS) <= set(ids)


def test_build_is_deterministic() -> None:
    catalog = load_catalog()
    assert json.dumps(build_ssp(catalog)) == json.dumps(build_ssp(catalog))


def test_demo_writes_documents_that_trestle_accepts(tmp_path: Path, capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo", "--out", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "validate with compliance-trestle" in out
    assert main(["validate", str(tmp_path / "ssp.json"), str(tmp_path / "profile.json")]) == 0
