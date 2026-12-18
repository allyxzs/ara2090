"""Core of ARA 2090 Robot Pet Notebook.

A robot pet on its charging dock can calm a therapy room or keep an
allergic home company — and can also quietly replace real animal and
human contact, record the room, or be believed alive. This notebook
scores robot-pet entries you describe: observed benefit (engagement and
stress change across sessions), care burden (maintenance, cost, time)
and limit risks (replacing real contact, believed-alive, data recording).
It observes nothing by itself and makes no therapeutic claim: it reasons
over the numbers you log.
"""

PET_TYPES = ("seal", "cat", "dog", "bird", "dino")
SETTINGS = ("therapy", "home", "school", "care")


class NotebookError(ValueError):
    pass


def _num(obj, key, lo, hi, eid):
    v = obj.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi:
        raise NotebookError(f"entry {eid}: {key} must be a number {lo}..{hi}")
    return float(v)


def _bool(obj, key, eid):
    v = obj.get(key)
    if not isinstance(v, bool):
        raise NotebookError(f"entry {eid}: {key} must be true or false")
    return v


def validate_entry(raw, index):
    if not isinstance(raw, dict):
        raise NotebookError(f"entry {index} must be an object")
    eid = raw.get("id") if isinstance(raw.get("id"), str) and raw["id"].strip() else f"P{index + 1}"
    name = raw.get("name") if isinstance(raw.get("name"), str) and raw["name"].strip() else eid
    if raw.get("petType") not in PET_TYPES:
        raise NotebookError(f"entry {eid}: petType must be one of {', '.join(PET_TYPES)}")
    if raw.get("setting") not in SETTINGS:
        raise NotebookError(f"entry {eid}: setting must be one of {', '.join(SETTINGS)}")
    return {
        "id": eid, "name": name, "petType": raw["petType"], "setting": raw["setting"],
        "sessionsPerWeek": _num(raw, "sessionsPerWeek", 0, 21, eid),
        "minutesPerSession": _num(raw, "minutesPerSession", 0, 480, eid),
        "engagement": _num(raw, "engagement", 0, 10, eid),
        "stressBefore": _num(raw, "stressBefore", 0, 10, eid),
        "stressAfter": _num(raw, "stressAfter", 0, 10, eid),
        "maintenanceMinWeek": _num(raw, "maintenanceMinWeek", 0, 10080, eid),
        "costMonthly": _num(raw, "costMonthly", 0, 100000, eid),
        "realContactHoursWeek": _num(raw, "realContactHoursWeek", 0, 168, eid),
        "hasAllergy": _bool(raw, "hasAllergy", eid),
        "believesAlive": _bool(raw, "believesAlive", eid),
        "recordsData": _bool(raw, "recordsData", eid),
    }


def score_entry(e):
    calm_gain = round(e["stressBefore"] - e["stressAfter"], 1)
    weekly_minutes = e["sessionsPerWeek"] * e["minutesPerSession"]
    # Benefit: engagement (50) + calm gain up to +10 (30) + regular
    # sessions up to 7/week (20); a stress increase subtracts up to 20.
    benefit = e["engagement"] * 5 + max(0.0, calm_gain) / 10 * 30 \
        + min(e["sessionsPerWeek"], 7) / 7 * 20
    if calm_gain < 0:
        benefit -= min(20.0, -calm_gain * 4)
    benefit = round(max(0.0, min(100.0, benefit)), 1)
    # Burden: maintenance up to 180 min/week (40), cost up to 300/month
    # (35), session time up to 600 min/week (25).
    burden = round(min(e["maintenanceMinWeek"], 180) / 180 * 40
                   + min(e["costMonthly"], 300) / 300 * 35
                   + min(weekly_minutes, 600) / 600 * 25, 1)
    # Limit risk: thin real contact under 3 h/week (30), believed alive
    # (25), records data (25), no calm gain (20).
    limit_risk = round(max(0.0, 3 - e["realContactHoursWeek"]) / 3 * 30
                       + (25 if e["believesAlive"] else 0)
                       + (25 if e["recordsData"] else 0)
                       + (20 if calm_gain <= 0 else 0), 1)
    suitability = round(benefit * 0.55 + (100 - burden) * 0.25
                        + (100 - limit_risk) * 0.20, 1)

    flags = []
    if calm_gain <= 0:
        flags.append("no-calm-gain")
    if e["realContactHoursWeek"] < 2:
        flags.append("replaces-real-contact")
    if e["believesAlive"]:
        flags.append("believes-alive")
    if e["recordsData"]:
        flags.append("records-data")
    if e["maintenanceMinWeek"] > 120:
        flags.append("high-maintenance")
    if e["costMonthly"] > 200:
        flags.append("high-cost")

    notes = []
    if e["hasAllergy"]:
        notes.append("allergy-friendly")
    if calm_gain >= 3:
        notes.append("strong-calm-gain")
    if e["setting"] == "therapy":
        notes.append("therapy-supervised")

    verdict = "keep" if suitability >= 70 else "adjust" if suitability >= 50 else "reconsider"
    return {**e, "calmGain": calm_gain, "weeklyMinutes": round(weekly_minutes, 1),
            "benefitScore": benefit, "burdenScore": burden, "limitRisk": limit_risk,
            "suitability": suitability, "verdict": verdict, "flags": flags, "notes": notes}


def analyze(entries):
    if isinstance(entries, dict):
        entries = entries.get("entries")
    if not isinstance(entries, list) or not entries:
        raise NotebookError('input must be a list of entries or {"entries":[...]} with at least one')
    scored = sorted((score_entry(validate_entry(r, i)) for i, r in enumerate(entries)),
                    key=lambda s: -s["suitability"])
    flag_counts = {}
    for s in scored:
        for f in s["flags"]:
            flag_counts[f] = flag_counts.get(f, 0) + 1
    n = len(scored)
    return {
        "count": n,
        "meanSuitability": round(sum(s["suitability"] for s in scored) / n, 1),
        "meanCalmGain": round(sum(s["calmGain"] for s in scored) / n, 1),
        "totalWeeklyMinutes": round(sum(s["weeklyMinutes"] for s in scored), 1),
        "totalMonthlyCost": round(sum(s["costMonthly"] for s in scored), 1),
        "keep": sum(1 for s in scored if s["verdict"] == "keep"),
        "adjust": sum(1 for s in scored if s["verdict"] == "adjust"),
        "reconsider": sum(1 for s in scored if s["verdict"] == "reconsider"),
        "best": scored[0]["name"],
        "flagCounts": flag_counts,
        "entries": scored,
    }


DEMO_ENTRIES = [
    {"id": "P1", "name": "Harbor Seal at the Clinic", "petType": "seal", "setting": "therapy",
     "sessionsPerWeek": 3, "minutesPerSession": 30, "engagement": 8, "stressBefore": 7,
     "stressAfter": 4, "maintenanceMinWeek": 45, "costMonthly": 120,
     "realContactHoursWeek": 6, "hasAllergy": False, "believesAlive": False,
     "recordsData": False},
    {"id": "P2", "name": "Allergy-Safe Cat at Home", "petType": "cat", "setting": "home",
     "sessionsPerWeek": 7, "minutesPerSession": 25, "engagement": 7, "stressBefore": 5,
     "stressAfter": 3, "maintenanceMinWeek": 30, "costMonthly": 60,
     "realContactHoursWeek": 8, "hasAllergy": True, "believesAlive": False,
     "recordsData": False},
    {"id": "P3", "name": "Classroom Dino", "petType": "dino", "setting": "school",
     "sessionsPerWeek": 2, "minutesPerSession": 40, "engagement": 9, "stressBefore": 6,
     "stressAfter": 5, "maintenanceMinWeek": 60, "costMonthly": 90,
     "realContactHoursWeek": 10, "hasAllergy": False, "believesAlive": True,
     "recordsData": True},
    {"id": "P4", "name": "Care-Home Dog", "petType": "dog", "setting": "care",
     "sessionsPerWeek": 5, "minutesPerSession": 35, "engagement": 8, "stressBefore": 8,
     "stressAfter": 5, "maintenanceMinWeek": 90, "costMonthly": 150,
     "realContactHoursWeek": 4, "hasAllergy": True, "believesAlive": True,
     "recordsData": False},
    {"id": "P5", "name": "Always-Recording Bird", "petType": "bird", "setting": "home",
     "sessionsPerWeek": 7, "minutesPerSession": 90, "engagement": 6, "stressBefore": 5,
     "stressAfter": 6, "maintenanceMinWeek": 150, "costMonthly": 260,
     "realContactHoursWeek": 1, "hasAllergy": False, "believesAlive": True,
     "recordsData": True},
    {"id": "P6", "name": "Weekend Visitor Cat", "petType": "cat", "setting": "home",
     "sessionsPerWeek": 2, "minutesPerSession": 45, "engagement": 6, "stressBefore": 4,
     "stressAfter": 3, "maintenanceMinWeek": 20, "costMonthly": 40,
     "realContactHoursWeek": 12, "hasAllergy": False, "believesAlive": False,
     "recordsData": False},
]


def demo():
    return analyze(DEMO_ENTRIES)


def chart_svg(entries=None):
    """Deterministic SVG: suitability (cyan) vs burden (slate) per entry."""
    a = analyze(entries if entries is not None else DEMO_ENTRIES)
    width, row_h, top = 880, 64, 92
    height = top + a["count"] * row_h + 46
    x0, x1 = 270, 800

    def scale(v):
        return x0 + v / 100 * (x1 - x0)

    rows = []
    for i, s in enumerate(a["entries"]):
        y = top + i * row_h
        name = s["name"].replace("&", "&amp;").replace("<", "&lt;")
        rows.append(
            f'<text x="36" y="{y + 20}" class="name">{s["id"]} · {name}</text>'
            f'<rect x="{x0}" y="{y}" width="{scale(s["suitability"]) - x0:.1f}" height="16" rx="8" fill="#22d3ee"/>'
            f'<text x="{scale(s["suitability"]) + 10:.1f}" y="{y + 13}" class="val">{s["suitability"]:.1f}</text>'
            f'<rect x="{x0}" y="{y + 24}" width="{scale(s["burdenScore"]) - x0:.1f}" height="12" rx="6" fill="#64748b" opacity="0.9"/>'
            f'<text x="{scale(s["burdenScore"]) + 10:.1f}" y="{y + 34}" class="val">{s["burdenScore"]:.1f}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<style>.t{{font:700 24px system-ui,sans-serif;fill:#cffafe}}.s{{font:14px system-ui,sans-serif;fill:#8fc7d4}}.name{{font:600 14px system-ui,sans-serif;fill:#a5f3fc}}.val{{font:600 13px system-ui,sans-serif;fill:#cffafe}}</style>
<rect width="{width}" height="{height}" rx="24" fill="#04141a"/>
<text x="36" y="44" class="t">ARA 2090 · Robot pet notebook</text>
<text x="36" y="68" class="s">Suitability (cyan) vs care burden (slate), 0–100 · demo 2026-12-18</text>
{chr(10).join(rows)}
<text x="36" y="{height - 18}" class="s">Local and private · fictional demo data · no therapeutic claim</text>
</svg>
'''
