"""A seven-day desk-break plan — a make.fun entry.

Writes the seven-day plan to entry.txt.
"""
import os

TEXT = 'Day 1 - Neck & shoulders: slow neck half-circles x4 each side; shoulder shrugs x10, hold 3s each. Day 2 - Eye rest: 20-20-20 rule (20 seconds looking 20 feet away), slow blinks x20, warm-palm eye cover 30s. Day 3 - Posture reset: sit tall, chin tucks x10; chest opener - clasp hands behind your back, lift gently, 15s x3. Day 4 - Standing spine: side bends x6 each side, gentle torso twists x8, calf raises x15. Day 5 - Wrists & hands: wrist circles x10 each way, finger spreads x10, prayer press 15s x2. Day 6 - Breathing reset: box breathing - inhale 4, hold 4, exhale 4, hold 4, for 6 rounds, seated tall. Day 7 - Full mix: 1 minute each of neck rolls, eye palming, chest opener, standing twists and box breathing.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
