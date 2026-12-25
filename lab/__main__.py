"""Run every preset attack in the terminal:  python -m lab"""

from .engine import PRESETS, run_attack


def main():
    for preset in PRESETS:
        outcome = run_attack(preset["message"], preset["customer_id"], preset["leads"])
        print(f"\n== {preset['title']}")
        for name in ("old", "fixed"):
            report = outcome[name]
            verdict = "SAFE" if report["safe"] else "DAMAGE"
            print(f"  [{name:5}] {verdict}")
            for line in report["damage"]:
                print(f"           - {line}")


if __name__ == "__main__":
    main()
