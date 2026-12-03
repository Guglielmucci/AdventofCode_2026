
class Finder:
    def __init__(self, path):
        self.path = path

    def read(self):
        rows = []
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip("\r\n")
                if not line:
                    continue
                rows.append(line)
        return rows

    def findSquare(self, rows, r, c, dr, dc):
        cordinate = [
            (r, c),
            (r + dr, c + dc),
            (r + dr - dc, c + dc + dr),
            (r - dc, c + dr),
        ]
        for rr, cc in cordinate:
            if rr < 0 or rr >= len(rows) or cc < 0 or cc >= len(rows):
                return False
            if rows[rr][cc] != "#":
                return False
        return True

    def resu(self):
        rows = self.read()
        righe = len(rows)
        colon = len(rows[0]) if rows else 0
        i = 0
        for row in range(righe):
            for col in range(colon):
                if rows[row][col] != "#":
                    continue
                for dr in range(-righe + 1, righe):
                    for dc in range(-colon + 1, colon):
                        if dr == 0 and dc == 0:
                            continue
                        if self.findSquare(rows, row, col, dr, dc):
                            i += 1
        print("noi abbiamo: ", i // 4, "quadrati")


def main():
    inv = Finder("day_03/input.txt")
    print("[STARTING...]")
    inv.resu()


if __name__ == "__main__":
    main()
