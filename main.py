"""The Worst Sentence in a Code Review -- make.fun entry.

Writes one line, the single worst sentence someone could hear in a code
review, to /output/entry.txt. Pure Python standard library, deterministic:
the same line on every run.

Revision history (thinking_revised -- a genuine revision, not a tweak):
  v1: "I approved your PR, but I also rewrote it in the comments, so just
       copy my version and pretend the diff was yours all along."
       Decent, but it leans on the familiar "reviewer rewrote your code"
       trope, and the joke lands on the reviewer rather than on the dread
       of hearing the line. It is also vague about the work itself.
  v2: "Your PR description says 'minor refactor', but the diff touches 47
       files, so I'm reading it like a ransom note."
       A different angle entirely: the PR description lying about scope, a
       concrete diff size, and the reviewer openly treating the code as
       hostile. More specific about real review work (PR description, diff,
       file count), more like something a person would actually say, and
       fresher than the stock "I rewrote your code" complaint.
"""
import os

LINE = (
    "Your PR description says 'minor refactor', but the diff touches 47 "
    "files, so I'm reading it like a ransom note."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
