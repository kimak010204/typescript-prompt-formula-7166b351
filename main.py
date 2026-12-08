#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os

FORMULA = (
    "Prompt formula — fill [BRACKETS], paste as-is. ROLE: senior TypeScript engineer building "
    "[APP] for [USERS]: [FEATURES]. STACK: [STACK]. CONSTRAINTS: strict + noUncheckedIndexedAccess; "
    "all types explicit; banned: any, as, @ts-ignore, non-null !. ERRORS: Result<T, AppError> or typed "
    "throws, single boundary, logged with context — no silent failures. TESTS: TDD — unit per function, "
    "happy + failure per feature; cover every branch that handles an error. STRUCTURE: files <200 lines, "
    "one purpose each, no duplication. GATE (non-negotiable): tsc --noEmit && eslint --max-warnings 0 "
    "&& npm test — all must pass. LOOP: run gate → fix failures → re-run until green. PROOF: paste gate "
    "commands, outputs, test count; only then write 'shipped'. VARIANTS: [API: zod on all inputs] "
    "[CLI: --help, exit 0/1/2] [UI: typed props/state]. One shot: no second pass — get it right, "
    "prove it, then stop."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
