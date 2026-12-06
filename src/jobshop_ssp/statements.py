"""MODEL implementation statements for an invented 20-person machine shop.

Each entry: requirement ID -> (implementation state, statement). Requirements without an
entry are written into the plan as "planned". No dates or quantities are invented here:
values such as inactivity periods stay with the shop's own policy.
"""

from __future__ import annotations

STATEMENTS: dict[str, tuple[str, str]] = {
    "SP_800_171_03.01.01": (
        "implemented",
        "The office manager requests every account through the shared ticket list. The IT "
        "contractor creates it in the cloud directory and disables it after the inactivity "
        "period set in the shop's access policy, and on the last working day of a leaver.",
    ),
    "SP_800_171_03.01.02": (
        "implemented",
        "Customer drawings marked CUI live in one restricted folder of the cloud file service. "
        "Access is granted per job through group membership and removed when the job closes.",
    ),
    "SP_800_171_03.01.05": (
        "partial",
        "Machinists and office staff use standard accounts; the two administrator accounts are "
        "held by the IT contractor. A periodic review of folder permissions is not yet scheduled.",
    ),
    "SP_800_171_03.01.10": (
        "partial",
        "Office endpoints lock after the inactivity period set by policy. Shop-floor terminals at "
        "the machines do not yet lock automatically.",
    ),
    "SP_800_171_03.01.12": (
        "implemented",
        "Remote access is possible only to the cloud service, with multi-factor authentication. "
        "There is no remote connection into the shop-floor network.",
    ),
    "SP_800_171_03.02.01": (
        "implemented",
        "All employees complete security awareness training when hired and every year; "
        "completion is tracked in the training sheet kept by the office manager.",
    ),
    "SP_800_171_03.03.01": (
        "partial",
        "The cloud service's audit log is enabled for sign-ins and file access. The shop-floor "
        "network and machine controllers are not yet logged.",
    ),
    "SP_800_171_03.04.01": (
        "partial",
        "Office endpoints follow one documented build. Machine controllers are documented in the "
        "machine list only, without a baseline configuration.",
    ),
    "SP_800_171_03.05.01": (
        "partial",
        "Every person has a unique account on office systems. Two machine controllers still use "
        "a shared operator login; this exception is in the plan of action.",
    ),
    "SP_800_171_03.05.03": (
        "implemented",
        "Multi-factor authentication is required for every cloud account, administrators included.",
    ),
    "SP_800_171_03.06.01": (
        "partial",
        "A one-page incident plan names the IT contractor and the prime contractor's security "
        "contact. It has not yet been tested in an exercise.",
    ),
    "SP_800_171_03.07.04": (
        "implemented",
        "Diagnostic tools brought by machine vendors are checked by the IT contractor before "
        "they connect to a controller.",
    ),
    "SP_800_171_03.08.01": (
        "implemented",
        "Printed CUI drawings are kept in a locked cabinet in the office when not at a machine.",
    ),
    "SP_800_171_03.08.03": (
        "implemented",
        "Retired drives are destroyed by a certified vendor; the certificates are kept with the "
        "asset list.",
    ),
    "SP_800_171_03.08.07": (
        "partial",
        "USB storage is blocked on office endpoints. Machine controllers still accept programs "
        "from shop-owned USB drives, which are kept in the office.",
    ),
    "SP_800_171_03.09.01": (
        "implemented",
        "People who handle CUI are screened before access, as required by the prime contractor's "
        "flow-down terms.",
    ),
    "SP_800_171_03.10.01": (
        "implemented",
        "Badge access protects the office, where CUI is stored; the office manager keeps the list "
        "of authorized badges.",
    ),
    "SP_800_171_03.11.01": (
        "partial",
        "A first risk assessment was carried out with the IT contractor. It is to be repeated "
        "every year and after major changes; the next date is not yet set.",
    ),
    "SP_800_171_03.13.01": (
        "implemented",
        "A firewall separates the office network, the shop-floor network and guest Wi-Fi. The "
        "shop-floor network has no direct internet access.",
    ),
    "SP_800_171_03.13.08": (
        "implemented",
        "CUI is encrypted in transit by the cloud service and at rest on office endpoints by "
        "full-disk encryption.",
    ),
    "SP_800_171_03.14.01": (
        "partial",
        "Office endpoints receive security updates every month. Machine controllers are updated "
        "only when the machine vendor releases an update.",
    ),
    "SP_800_171_03.14.02": (
        "implemented",
        "Malicious code protection runs on every office endpoint and is managed centrally.",
    ),
    "SP_800_171_03.15.02": (
        "implemented",
        "This document is the system security plan. The shop manager reviews it every year and "
        "after changes to the system.",
    ),
}
