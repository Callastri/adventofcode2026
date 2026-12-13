def read_file():
    with open("input.txt", "r") as file:
        return file.read().strip().split("\n")
barcodelijst = read_file()

# print(barcodelijst)

def past(barcode, k):
    kleurgroep = {}     # lege dictionary kleurgroep

    for positie, letter in enumerate(barcode): 
        groep = positie % k
        if letter == "?":
            continue
        if groep not in kleurgroep:
            kleurgroep[groep] = letter
        elif letter != kleurgroep[groep]:
            return False    
    return True

# print(past("o??v???y", 5))
# print(past("o??v???y", 4))
# print(past("rgbrgbrgbr", 3))
# print(past("rgbrgbrgbr", 2))

def find_k(barcode):
    for i in range(len(barcode)):
        k = i + 1
        if past(barcode, k):
            break
    return k       

# print(find_k("rgbrgbrgbr"))
# print(find_k("?rv"))
# print(find_k("o??v???y"))
# print(find_k("??bg?v??"))
# print(find_k("??b?????"))
# print(find_k("???"))

def part1(barcodelijst):  # deze parameter barcodelijst is niet hetzelfde als de variabele barcodelijst.
    totaal = 0
    # elke barcode overlopen
    for c in barcodelijst:
        totaal += find_k(c)
    return totaal

print(part1(barcodelijst))

# controle functie
# print(part1(["???", "?rv"]))

def join_lijst(barcodelijst):
    lange_barcode = "".join(barcodelijst)
    return lange_barcode

# print(join_lijst(barcodelijst))
# print(len(join_lijst(barcodelijst)))


def part2(barcodelijst):
    k = find_k(join_lijst(barcodelijst))
    return k

print(part2(barcodelijst))