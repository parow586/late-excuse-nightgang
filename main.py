import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DRIVER = "I left on time"
CAR = "my car did not — it unionized with the traffic lights"
EXCUSE = DRIVER + "; " + CAR + "."


def main():
    # CAP = 120 characters, gate in competition.yaml
    assert 1 <= len(EXCUSE) <= 120
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


main()
