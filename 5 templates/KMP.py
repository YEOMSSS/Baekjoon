def makeTable(target):
    patternSize = len(target)
    table = [0] * patternSize
    j = 0
    for i in range(1, patternSize):
        # 현재 앞부분이 틀렸으니, 그보다 작은 앞부분 후보로 간다.
        while j > 0 and target[i] != target[j]:
            j = table[j - 1]
        # j와 i가 같으면 그냥 연장된다.
        if target[i] == target[j]:
            table[i] = j + 1
            j += 1
    return table


def KMP(data, target):
    table = makeTable(target)
    dLen = len(data)
    tLen = len(target)

    dP = 0
    tP = 0
    count = 0
    locs = []
    for dP in range(0, dLen):
        while tP > 0 and data[dP] != target[tP]:
            tP = table[tP - 1]
        if data[dP] == target[tP]:
            if tP == tLen - 1:
                count += 1
                locs.append(dP - tLen + 1 + 1)
                tP = table[tP]
            else:
                tP += 1
    return count, locs
