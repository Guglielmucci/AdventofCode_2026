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
        mappa = self.read()
        start = self.COLORI[0]
        tot = 0
        for end in mappa:
            if end not in self.COLORI:
                continue
            tot += self.distanza(start, end)
            start = end
        return tot


def main():
    cal = Traveling("input.txt")
    print(cal.resu())


if __name__ == "__main__":
    main()
