import sys
import math

from collections import Counter


class Inventory:
    def __init__(self, path):
        self.path = path

    def read(self):
        rows = []
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                rows.append(int(line))
        return rows

    def less3(self):
        conto = Counter(self.read())
        ordinati = (
            sorted(
                conto.items(),
                key=lambda kv: (-kv[1], kv[0])
            )
        )
        return [item for item, _ in ordinati[-3:]]

    def resu(self):
        prodotto = math.prod(self.less3())
        sys.stdout.write(str(prodotto) + "\n")
        return prodotto


def main():
    inv = Inventory("input.txt")
    inv.resu()


if __name__ == "__main__":
    main()
