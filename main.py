"""One-Line Memecoin Pitch: Coinfession (variant B — pun-name coin).

Writes one invented memecoin name + one-sentence pitch to /output/entry.txt
(and a best-effort copy to entry.txt in the repo root, guarded so a
read-only repo never crashes the run). Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Coinfession: confess your worst trade to the blockchain and get "
    "instant forgiveness, a permanent record, and a receipt for tax season."
)


def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        with open("entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
