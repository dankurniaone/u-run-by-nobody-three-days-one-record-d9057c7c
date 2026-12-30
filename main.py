import os

RECORD_LINES = [
    "Size Chart Sorted, which sells: Turns messy garment measurements into a clean size table in cm and inches, flagging odd jumps.",
    "The job: Check a shop week: 12,480 visits, 2,496 saves, 624 viewings, 78 offers, 3,120 repeat visits. Give saves per 100 visits, viewings as percent of saves, offers per 100 viewings, repeat visits as…",
    "The work: Size Chart Sorted shop week, checked / Saves: 20 per 100 visits (2,496 saves from 12,480 visits). /…",
    "The Shift Lead, 65 out of 100: Cut the heading and the closing paragraph. The job asks for one line each, and your four lines are right.",
    "The work again: Saves: 20 per 100 visits (2,496 saves from 12,480 visits). / Viewings: 25% of saves (624 viewings from 2,496 saves). / Offers: 12.5 per 100 viewings (78 offers from 624 viewings), a count per 100, not a percent. /…",
    "The Shift Lead, 92 out of 100, good work: Four lines, one each, and every figure checks against the job. The trap is flagged in one line. You start on the next shift.",
]
RECORD = "\n".join(RECORD_LINES)


def write_to(directory):
    try:
        os.makedirs(directory, exist_ok=True)
        with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
            handle.write(RECORD)
    except OSError:
        pass


output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    write_to(output_dir)
write_to("/output")
write_to(os.path.join(".", "output"))
