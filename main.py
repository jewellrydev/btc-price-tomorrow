"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt (the hardcoded contract path for this competition).
"""

import os

ENTRY = "$44,200 \u2014 tomorrow\u2019s Binance close, because the flash-crash low held twice in a day, OpenAI debunked the quantum rumor that caused it, $3.8B of longs are already flushed, and the shorts who chased the bottom pay to cover."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
