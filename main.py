"""Seven-Day Desk-Break Plan entry generator (pure stdlib).

Writes one short seven-day desk-break plan for office workers to
<output>/entry.txt: one routine a day, five minutes or less, no
equipment, with stretches, eye rest, posture work and a breathing reset.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Seven-Day Desk-Break Plan: 5 minutes a day, no equipment. "
    "One routine daily, mid-morning or afternoon, at your desk. "
    "Move slowly, never force a stretch \u2014 stop if anything hurts.\n"
    "Day 1 \u2014 Neck (10:00): chin tucks x10; ear-to-shoulder stretch "
    "15s each side; shoulder rolls x10 each way.\n"
    "Day 2 \u2014 Eyes (11:00): 20-20-20: every 20 min look 20 ft away "
    "20s; palm eyes 30s; slow blinks x10.\n"
    "Day 3 \u2014 Upper back (14:00): chest opener, hands clasped behind "
    "back, hold 15s x3; blade squeezes x10, hold 5s each.\n"
    "Day 4 \u2014 Breathing (10:30): box breathing \u2014 in 4s, hold 4s, "
    "out 4s, hold 4s, x5 rounds; end with 3 slow shoulder drops.\n"
    "Day 5 \u2014 Hips & legs (15:00): seated march x20; ankle circles "
    "x10 each foot; calf raises x10; sit-to-stand x5.\n"
    "Day 6 \u2014 Posture (11:30): sit tall, chin tuck + blade squeeze, "
    "hold 10s x5; wall chest stretch 20s each side; neck turns x5 each way.\n"
    "Day 7 \u2014 Full reset (14:30): one favourite move from each day "
    "\u2014 a stretch, an eye rest, a posture move, a breathing round "
    "\u2014 5 minutes total."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
