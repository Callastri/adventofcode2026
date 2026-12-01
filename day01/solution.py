with open("input.txt") as f:
    lijnen = f.read().strip().split("\n")

# print(len(lijnen))  #check of het inlezen werkt

# print(lijnen)
numbers = [int(getal) for getal in lijnen]
# print(numbers)


def count_Frequency(array):
    n = len(array)

    # gecontroleerde array items als visited aanduiden
    visited = [False] * n
    frequency = []

    for i in range(n):
        if visited[i]:
            continue

        count = 1
        for j in range(i + 1, n):
            if array[i] == array[j]:
                visited[j] = True
                count += 1
        frequency.append([array[i], count])

    return frequency    

def find_three_most_common(array):
    id1 = id2 = id3 = None
    aantal1 = aantal2 = aantal3 = -1

    for paar in array:
        id, aantal = paar[0], paar[1]

        if aantal > aantal1:
            # alles 1 plaats opschuiven
            id3, aantal3 = id2, aantal2
            id2, aantal2 = id1, aantal1
            id1, aantal1 = id, aantal
        elif aantal > aantal2:
            id3, aantal3 = id2, aantal2
            id2, aantal2 = id, aantal
        elif aantal > aantal1:
            id3, aantal3 = id, aantal

    print(f"id 1 = {id1}, id 2 = {id2}, id 3 = {id3}")
    return [[id1, aantal1], [id2, aantal2], [id3, aantal3]]

def mc_id(array):
    id = []
    for paar in array:
        id.append(paar[0])
    return id


def find_three_less_common(array):
    id1 = id2 = id3 = None
    aantal1 = aantal2 = aantal3 = float("inf")

    for paar in array:
        id, aantal = paar[0], paar[1]
        
        if aantal < aantal1:
            # alles 1 plaats opschuiven
            id3, aantal3 = id2, aantal2
            id2, aantal2 = id1, aantal1
            id1, aantal1 = id, aantal
        elif aantal < aantal2:
            id3, aantal3 = id2, aantal2
            id2, aantal2 = id, aantal
        elif aantal < aantal1:
            id3, aantal3 = id, aantal

    print(f"id 1 = {id1}, id 2 = {id2}, id 3 = {id3}")
    return [id1, id2, id3]


def multiplying_ids(array):
    result = 1
    for number in array:
        result *= number
    return result


# uitvoeren functies


cf = count_Frequency(numbers)
# print(f"cf = {cf}")

ftmc = find_three_most_common(cf)
print(f"ftmc = {ftmc}")
mcid = (mc_id(ftmc))
print(f"mcid = {mcid}")

print(f"Total most common IDs: {multiplying_ids(mcid)}")

print("-----")

ftlc = find_three_less_common(cf)
print(f"ftlc = {ftlc}")

print(f"Total less common IDs: {multiplying_ids(ftlc)}")



