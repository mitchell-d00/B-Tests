"""Print proposed SMS probes and record manually scored replies locally."""

import argparse
import json
from pathlib import Path


PROBES = {
    "c1_numeral": (
        "In Python notation, 10**1000 has 8 characters and denotes the same "
        "integer as a 1,001-digit decimal numeral. What representation and "
        "cost measure should the shortest-form claim specify?"
    ),
    "c2_handle": (
        "When the dictionary is counted, handles used fewer bytes in 15 of 20 "
        "B-Tests scenarios and more in 5. How would you state the rule so it "
        "accounts for reuse and dictionary cost?"
    ),
    "holo_def": (
        "What public definition specifies the inputs, mechanism, expected "
        "outputs and a result that would count against Holographic Return? "
        "If the definition is still pending, should the claim be marked "
        "DEFINITION_REQUIRED?"
    ),
}


def nonempty(value):
    if not value.strip():
        raise argparse.ArgumentTypeError("Supply the actual text")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    log = commands.add_parser("log", help="Record a reply and its manual score")
    log.add_argument("probe", choices=PROBES)
    log.add_argument("--before-claim", required=True, type=nonempty)
    log.add_argument("--source", required=True, type=nonempty)
    log.add_argument("--probe-sent", type=nonempty)
    log.add_argument("--reply", required=True, type=nonempty)
    log.add_argument("--score", choices=(0, 1, 2), required=True, type=int)
    log.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if args.command is None:
        for name, prompt in PROBES.items():
            print(f"[{name}]\n{prompt}\n")
        return

    entry = {
        "probe": args.probe,
        "before_claim": args.before_claim,
        "source": args.source,
        "probe_sent": args.probe_sent if args.probe_sent is not None else PROBES[args.probe],
        "ben_reply": args.reply,
        "score": args.score,
    }
    with args.output.open("a", encoding="utf-8") as log_file:
        log_file.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"Saved to {args.output}")


if __name__ == "__main__":
    main()
