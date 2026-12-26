"""Write the small-job shift script to /output/entry.txt.

The script has every part the bounty asks for, in order: the company and
what it sells, the small job, the work handed in, a first score and the
shift lead's request, the work again after the fix, and a last score with
the shift lead's last word. The work itself is shown both times, so the
improvement the lead asked for can be read, not taken on trust.
"""

import os

SCRIPT = """\
Company: Fernway, which sells a notebook app that syncs offline.
Job: rewrite our three error messages so a new user knows what to do.
Work, first try:
1. Sync failed. Try again later.
2. That file is too big.
3. We could not read that note.
Shift lead: 62/100. Clear, but each one must say what happens to the
user's notes and give one next step.
Work, second try:
1. You are offline, so this note is saved on this device only. It will
sync by itself when you reconnect; nothing is lost.
2. That file is over the 25 MB limit, so it was not added. Shrink it or
split it, then attach it again; your note is unchanged.
3. We could not open that note, so we left it exactly as it was. Tap
Retry, and if it fails again, export a copy before you edit it.
Shift lead: 91/100. Every message now protects the note first, then
gives the user one clear thing to do. Hired.
"""


def main():
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    path = os.path.join(output_directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SCRIPT)


if __name__ == "__main__":
    main()
