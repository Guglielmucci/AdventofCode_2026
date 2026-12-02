from collections import Counter


class Traveling:
    COLORI = "roygbv"

    def __init__(self, path):
        self.path = path

    def read(self):
        with open(self.path, encoding="utf-8") as f:
            istruzioni = f.read()
        return istruzioni.strip()

    def distanza(self, start, end):
        n = len(self.COLORI)
        start = self.COLORI.index(start)
        end = self.COLORI.index(end)
        return ((end - start - 1) % n) + 1

    def resu(self):
        conto = Counter(c for c in self.read() if c in self.COLORI)
        start = self.COLORI[0]
        tot = 0
        while sum(conto.values()) > 0:
            bestDis = max(
                (end for end in self.COLORI if conto[end] > 0),
                key=lambda end: self.distanza(start, end)
            )
            tot += self.distanza(start, bestDis)
            start = bestDis
            conto[bestDis] -= 1
        return tot


def main():
    cal = Traveling("input.txt")
    print(cal.resu())


if __name__ == "__main__":
    main()
