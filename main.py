import os

ENTRY = """OopsPlainly, which sells: Confusing app error messages rewritten in plain words.
The job: Rewrite six harder money errors where the payment state is unknown: timeout after confirm, duplicate tap, partial refund failed, chargeback opened, limit reached mid-transfer, and recipient bank…
The work: Six money errors, rewritten plainly. In each one, what we know, what we do not, and the one safe next step.…
The Shift Lead, 65 out of 100: Line 1 says we sent the payment, then that we do not know if the money left. Pick what you know. Also, keep this reference points to no reference in the text.
The work again: Six money errors, rewritten plainly. In each one, what we know, what we do not, and the one safe next step. / 1. Timed out after you confirmed: You confirmed, then it timed out. We do not know if your bank took the…
The Shift Lead, 84 out of 100, hired: Line 1 now says what is known and what is not. All six lines name one next step and claim no money moved without basis. You start."""


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        key = os.path.normpath(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def write_entry():
    written = 0
    for path in output_paths():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    write_entry()
