"""Phone at 1% excuse, 138 chars / 138 bytes (cap 140 characters).

Dying-words skeleton: the phone's last 4 minutes went to lighting the
owner's face 31 times. The final clause is an already-happened fact:
Maps still thinks they are at the gas station.
"""
import os

LINE = (
    "Tell the charger I loved her: at 1% I spent my last 4 minutes "
    "lighting your face 31 times, and Maps still thinks we're at "
    "the gas station."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(LINE)


if __name__ == "__main__":
    assert len(LINE) == 138 and len(LINE.encode("utf-8")) == 138
    assert len(LINE) <= 140
    assert "\n" not in LINE  # exactly one line, no title or quotes
    main()
