"""CLI of ARA 2090 Robot Pet Notebook.

  bin/ara2090 demo [--json] [--lang en|pt|es]
  bin/ara2090 notebook exemplo/pets.json [--json]
  bin/ara2090 grafico [file.svg]
  bin/ara2090 serve
  bin/ara2090 --version
"""
import argparse
import json
import sys

from . import __version__
from .core import NotebookError, analyze, chart_svg, demo
from .server import serve

TITLES = {
    "en": "ARA 2090 — Robot Pet Notebook (demo, 2026-12-18)",
    "pt": "ARA 2090 — Caderno de Pet Robô (demo, 2026-12-18)",
    "es": "ARA 2090 — Cuaderno de Mascota Robot (demo, 2026-12-18)",
}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for s in summary["entries"]:
        print(f"- {s['id']} {s['name']:<28} suitability {s['suitability']:>5.1f} "
              f"{s['verdict']:<11} benefit {s['benefitScore']:.1f} "
              f"burden {s['burdenScore']:.1f} limit-risk {s['limitRisk']:.1f} "
              f"calm {s['calmGain']:+.1f}")
        if s["flags"]:
            print(f"    flags: {', '.join(s['flags'])}")
        if s["notes"]:
            print(f"    notes: {', '.join(s['notes'])}")
    print(f"{summary['count']} entries · mean suitability {summary['meanSuitability']} · "
          f"mean calm gain {summary['meanCalmGain']:+.1f} · "
          f"{summary['totalWeeklyMinutes']:.0f} min/week · "
          f"cost {summary['totalMonthlyCost']:.0f}/month · best: {summary['best']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "-v", "version"):
        print(f"ara2090 {__version__}")
        return 0
    ap = argparse.ArgumentParser(prog="ara2090", description=__doc__)
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "notebook", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            result = demo()
            print(json.dumps(result, indent=2) if a.json else "", end="")
            if not a.json:
                show(result, a.lang)
        elif a.cmd == "notebook":
            if not a.arg:
                print("usage: ara2090 notebook exemplo/pets.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                result = analyze(json.load(f))
            if a.json:
                print(json.dumps(result, indent=2))
            else:
                show(result, a.lang)
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (NotebookError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
