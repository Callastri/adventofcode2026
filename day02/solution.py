def read_file():
    with open("input.txt", "r") as file:
        return file.read().strip()


def part1(text):
    pattern = ["r", "o", "y", "g", "b", "v"]
    current_letter = "r"          # startpun
    count = 0

    for letter in text:
        stappen = (pattern.index(letter) - pattern.index(current_letter)) % 6
        if stappen == 0:
            stappen = 6         # zelfde letter is een volledige ronde dor stappen
        count += stappen
        print(f"{current_letter} -> {letter}: {stappen} stappen, totaal {count}")
        current_letter = letter     #terug starten op nieuwe letter
    return count

print(part1(read_file()))

def part2():
    return None