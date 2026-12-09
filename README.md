# jobshop-ssp-800-171

[![tests](https://github.com/philipp-gandolfi/jobshop-ssp-800-171/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/jobshop-ssp-800-171/actions/workflows/tests.yml)

**A small machine shop that wants defense work has to show how it protects Controlled Unclassified Information. jobshop-ssp-800-171 writes that System Security Plan in OSCAL, from NIST's official SP 800-171 Rev. 3 catalog, and checks it with compliance-trestle.**

Independent open-source project. Not affiliated with or endorsed by NIST, the Department of Defense or the OSCAL Compass project. The machine shop is invented; this is not compliance advice.

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · OSCAL · NIST SP 800-171 Rev. 3 catalog from usnistgov/oscal-content

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/jobshop-ssp-800-171?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `jobshop-ssp demo --out ssp`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/jobshop-ssp-800-171
cd jobshop-ssp-800-171
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
jobshop-ssp demo --out ssp
```

## What you will see

```text
Wrote ssp/ssp.json and ssp/profile.json; both validate with compliance-trestle.
Family                                   impl.  partial  planned
Access Control                               3        2       11
Awareness and Training                       1        0        1
Audit and Accountability                     0        1        7
Configuration Management                     0        1        9
Identification and Authentication            1        1        6
Incident Response                            0        1        4
Maintenance                                  1        0        2
Media Protection                             2        1        4
Personnel Security                           1        0        1
Physical Protection                          1        0        4
Risk Assessment                              0        1        2
Security Assessment and Monitoring           0        0        4
System and Communications Protection         2        0        8
System and Information Integrity             1        1        3
Planning                                     1        0        2
System and Services Acquisition              0        0        3
Supply Chain Risk Management                 0        0        3
All 97 requirements                         14        9       74
MODEL data: the shop and every statement are invented.
```

## The problem

For a 20-person shop, a System Security Plan often starts as a Word file that nobody can check against the 97 requirements. OSCAL makes the plan machine-readable, but most examples describe large agencies, not a shop with a firewall, a cloud file service and CNC machines on their own network.

## What it does

`jobshop-ssp demo` builds `ssp/ssp.json` from the bundled NIST SP 800-171 Rev. 3 catalog (withdrawn requirements excluded) and the MODEL statements in `statements.py`, writes the small resolution profile OSCAL needs to point at that catalog, and validates both with compliance-trestle's OSCAL models. It prints the status by family.

Every one of the 97 requirements appears exactly once. Where the invented shop has a statement, it says what is done and what is not yet done; everything else is recorded as **planned**, the honest state for a shop at the start. Statements contain no invented dates or numbers: periods such as account inactivity stay with the shop's own policy.

To adapt it: edit `statements.py`, run `jobshop-ssp build`, and `jobshop-ssp validate ssp/ssp.json ssp/profile.json`.

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

The same checks and the demo command run on Python 3.11 to 3.13 in GitHub Actions ([`tests.yml`](.github/workflows/tests.yml)) and in GitLab CI ([`.gitlab-ci.yml`](.gitlab-ci.yml)), so a copy of this repository on GitLab tests itself the same way.

## Status: alpha

Passing trestle's validation means the documents are well-formed OSCAL, not that a shop is compliant or would pass an assessment. The statements describe an invented shop. The catalog is bundled as published in usnistgov/oscal-content on 6 December 2026; check for newer releases.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/jobshop-ssp-800-171`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).
