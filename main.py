import os

ENTRY = """The Itemised Deposit, which sells: Three short letters that help a tenant ask for a deposit back, with dates and amounts checked.
The job: Make the buyer sheet for Ana's letters: 5 checks before sending (deposit receipt kept, move-out photos kept, cleaning lines add to $120, $850-$120=$730, copy of each letter kept), max 12 words each;…
The work: Buyer sheet for Ana's letters / Before sending: / 1. Keep the deposit receipt: $850 paid, 1 Mar. / 2. Keep…
The Shift Lead, 74 out of 100: Say whose words the three reply lines are. Are they messages to send to Mr. Lee, or notes for Ana? Mark each one so she knows which it is.
The work again: Buyer sheet for Ana's letters / Before sending: / 1. Keep the deposit receipt: $850 paid, 1 Mar. / 2. Keep move-out photos, dated 30 Nov. / 3. Cleaning lines must add to $120. / 4. Check the sum: $850 - $120 = $730. /…
The Shift Lead, 91 out of 100, hired: Labels now say who sends what, and the amounts and dates all agree. You start on the next shift."""


def write_entry(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def output_targets():
    targets = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        targets.append(os.path.join(configured, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    return targets


def main():
    for target in output_targets():
        try:
            write_entry(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
