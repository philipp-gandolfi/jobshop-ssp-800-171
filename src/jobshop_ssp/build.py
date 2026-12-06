"""Build the SSP from the official catalog and the MODEL statements; validate with trestle."""

from __future__ import annotations

import json
import uuid
from collections import Counter
from importlib import resources
from pathlib import Path
from typing import Any

from trestle.oscal import OSCAL_VERSION

from jobshop_ssp.statements import STATEMENTS

NAMESPACE = uuid.UUID("6f1f3c52-6e2b-4c1e-9a4e-2d8a9a1b7c11")
CATALOG_URL = (
    "https://raw.githubusercontent.com/usnistgov/oscal-content/main/"
    "nist.gov/SP800-171/rev3/json/NIST_SP800-171_rev3_catalog.json"
)
LAST_MODIFIED = "2026-12-06T00:00:00+00:00"
STATES = {"implemented", "partial", "planned", "alternative", "not-applicable"}


def uid(*parts: str) -> str:
    return str(uuid.uuid5(NAMESPACE, "/".join(parts)))


def load_catalog(path: Path | None = None) -> dict[str, Any]:
    if path is None:
        text = (
            resources.files("jobshop_ssp")
            .joinpath("data/NIST_SP800-171_rev3_catalog-min.json")
            .read_text(encoding="utf-8")
        )
    else:
        text = path.read_text(encoding="utf-8")
    data: dict[str, Any] = json.loads(text)
    return data


def requirements(catalog: dict[str, Any]) -> list[tuple[str, str, str]]:
    """(family title, requirement id, title) for every requirement not withdrawn."""
    out = []
    for group in catalog["catalog"]["groups"]:
        for control in group.get("controls", []):
            props = control.get("props", [])
            withdrawn = any(
                p.get("name") == "status" and p.get("value") == "withdrawn" for p in props
            )
            if not withdrawn:
                out.append((group["title"], control["id"], control["title"]))
    return out


def _metadata(title: str) -> dict[str, Any]:
    return {
        "title": title,
        "last-modified": LAST_MODIFIED,
        "version": "0.1.0",
        "oscal-version": OSCAL_VERSION,
        "roles": [
            {"id": "shop-manager", "title": "Shop manager"},
            {"id": "it-contractor", "title": "IT contractor"},
            {"id": "staff", "title": "Office staff and machinists"},
        ],
    }


def build_profile() -> dict[str, Any]:
    return {
        "profile": {
            "uuid": uid("profile"),
            "metadata": _metadata("Resolution profile: all NIST SP 800-171 Rev. 3 requirements"),
            "imports": [{"href": CATALOG_URL, "include-all": {}}],
        }
    }


def build_ssp(catalog: dict[str, Any]) -> dict[str, Any]:
    reqs = requirements(catalog)
    known = {r for _, r, _ in reqs}
    unknown = set(STATEMENTS) - known
    if unknown:
        raise ValueError(f"statements for unknown requirements: {sorted(unknown)}")
    this_system = uid("component", "this-system")
    implemented = []
    for _, req_id, _title in reqs:
        state, text = STATEMENTS.get(
            req_id,
            (
                "planned",
                "Not yet implemented. The requirement is in the plan of action; the shop "
                "manager assigns the owner and the date.",
            ),
        )
        if state not in STATES:
            raise ValueError(f"{req_id}: invalid state {state}")
        implemented.append(
            {
                "uuid": uid("req", req_id),
                "control-id": req_id,
                "by-components": [
                    {
                        "component-uuid": this_system,
                        "uuid": uid("by", req_id),
                        "description": text,
                        "implementation-status": {"state": state},
                    }
                ],
            }
        )
    return {
        "system-security-plan": {
            "uuid": uid("ssp"),
            "metadata": _metadata(
                "MODEL Machine Shop: System Security Plan, NIST SP 800-171 Rev. 3"
            ),
            "import-profile": {"href": "profile.json"},
            "system-characteristics": {
                "system-ids": [
                    {"identifier-type": "https://ietf.org/rfc/rfc4122", "id": uid("system")}
                ],
                "system-name": "MODEL Machine Shop information system",
                "description": (
                    "Invented example: a 20-person contract machine shop that receives customer "
                    "drawings marked CUI from a prime contractor, programs CNC machines and "
                    "ships parts. Office endpoints, a cloud email and file service, a firewall "
                    "and a separate shop-floor network."
                ),
                "security-sensitivity-level": "moderate",
                "system-information": {
                    "information-types": [
                        {
                            "uuid": uid("info", "cui-drawings"),
                            "title": "Controlled technical information in customer drawings",
                            "description": "Drawings and specifications received for a job.",
                        }
                    ]
                },
                "status": {"state": "operational"},
                "authorization-boundary": {
                    "description": (
                        "Office endpoints, the cloud email and file service tenant, the firewall, "
                        "the shop-floor network with its machine controllers, and the office "
                        "where printed drawings are stored."
                    )
                },
            },
            "system-implementation": {
                "users": [
                    {"uuid": uid("user", role), "title": title, "role-ids": [role]}
                    for role, title in [
                        ("shop-manager", "Shop manager"),
                        ("it-contractor", "IT contractor"),
                        ("staff", "Office staff and machinists"),
                    ]
                ],
                "components": [
                    {
                        "uuid": this_system,
                        "type": "this-system",
                        "title": "MODEL Machine Shop information system",
                        "description": "The whole system inside the authorization boundary.",
                        "status": {"state": "operational"},
                    }
                ],
            },
            "control-implementation": {
                "description": (
                    "How each NIST SP 800-171 Rev. 3 requirement is met. Requirements without "
                    "a statement are recorded as planned."
                ),
                "implemented-requirements": implemented,
            },
        }
    }


def summary(ssp: dict[str, Any], catalog: dict[str, Any]) -> list[tuple[str, Counter[str]]]:
    family = {r: f for f, r, _ in requirements(catalog)}
    counts: dict[str, Counter[str]] = {}
    for item in ssp["system-security-plan"]["control-implementation"]["implemented-requirements"]:
        state = item["by-components"][0]["implementation-status"]["state"]
        counts.setdefault(family[item["control-id"]], Counter())[state] += 1
    return list(counts.items())


def validate(ssp_path: Path, profile_path: Path) -> None:
    """Raise if trestle's OSCAL models reject either document."""
    from trestle.oscal import profile, ssp

    ssp.SystemSecurityPlan.oscal_read(ssp_path)
    profile.Profile.oscal_read(profile_path)
