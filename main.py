# One-Shot TypeScript Prompt Formula
# A reusable prompt formula for building a TypeScript app in one shot.
# Role setup, strict constraints, verification loop, generality, conciseness, in that order.
# The formula is reusable: only [APP] changes between projects.
import os

TEXT = "You are a senior TypeScript engineer. Build [APP] as one strict-mode TypeScript project: no any, no implicit any, every function typed, no external packages unless named. Constraints: keep files under 300 lines, prefer pure functions, handle every error with a typed Result, never use console.log in production code. Verification loop: run tsc --noEmit and the test suite; fix every error and re-run until both pass, then show the final file list. If a requirement is ambiguous, choose the narrowest type that fits and note the assumption in one line."
LIMIT = 1000

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
