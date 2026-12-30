# Authored by : marigold2003
# Date : 2026-12-27
# Link : https://www.acmicpc.net/problem/34991


import sys

input = sys.stdin.readline


# [Summary] toycppartoon

# S의 접두사이면서 toycartoon의 부분문자열인 것 중 가장 앞 가장 긴 문자열을 O라고 하자.
# O의 앞을 T, 뒤를 Y라 하자. O를 뺀 자리에 S를 넣고, S에서 T를 제외한 부분의 접미사이면서
# Y의 접두사인 가장 긴 문자열을 Y의 앞에서 지운다. 이게 이름의 후보가 된다.
# O가 존재하지 않으면 toycartoon +S가 후보가 된다.
# 만약 계정 이름의 후보의 길이가 20을 넘는다면 toycartoon을 출력한다.


def main() -> None:

    # [Ideas]

    # kmp를 하도 풀다오니까 이것도 kmp같냐... 할수있을거같긴하네;
    # 그냥 브루트포스 갈겨도 된다. S가 20글자인데 뭐.
    # 근데 kmp 갈겨버릴까? 왜 그랬어

    ##########

    # def makeTable(target):
    #     patternSize = len(target)
    #     table = [0] * patternSize
    #     j = 0
    #     for i in range(1, patternSize):
    #         while j > 0 and target[i] != target[j]:
    #             j = table[j - 1]
    #         if target[i] == target[j]:
    #             table[i] = j + 1
    #             j += 1
    #     return table

    # def KMP(data, target):
    #     table = makeTable(target)
    #     dLen = len(data)
    #     tLen = len(target)

    #     dP = 0
    #     tP = 0
    #     for dP in range(0, dLen):
    #         while tP > 0 and data[dP] != target[tP]:
    #             tP = table[tP - 1]
    #         if data[dP] == target[tP]:
    #             if tP == tLen - 1:
    #                 return dP - tLen + 1
    #             else:
    #                 tP += 1

    # S = input().rstrip()
    # TOY = "toycartoon"

    # for i in range(len(S), 0, -1):
    #     result = KMP(TOY, S[:i])
    #     if result is None:
    #         continue

    #     T = TOY[:result]
    #     Y = TOY[result + i :]
    #     realS = S[i:]

    #     for i in range(0, len(realS)):
    #         result = KMP(Y, realS[i:])
    #         if result != 0:
    #             continue

    #         Y = Y[len(realS[i:]) :]
    #         break

    #     if len(T + S + Y) > 20:
    #         print(TOY)
    #     else:
    #         print(T + S + Y)
    #     return

    # else:
    #     if len(TOY + "_" + S) > 20:
    #         print(TOY)
    #     else:
    #         print(TOY + "_" + S)
    #     return

    ##########

    TOY = "toycartoon"
    S = input().rstrip()

    N = len(S)
    for i in range(N, 0, -1):
        idx = TOY.find(S[:i])
        if idx != -1:
            break
    else:
        result = TOY + "_" + S
        print(result if len(result) <= 20 else TOY)
        return

    T = TOY[: idx + i]
    S = S[i:]
    Y = TOY[idx + i :]
    for i in range(len(S)):
        idx = Y.find(S[i:])
        if idx == 0:
            Y = Y[len(S) - i :]
            break

    result = T + S + Y
    print(result if len(result) <= 20 else TOY)

    ##########

    return


# [Review]

# 그냥 시작부터 브포로 풀걸........
# 괜히 kmp 써먹어보겠다고. 쓸때 안쓸때를 잘 가리자.


if __name__ == "__main__":
    main()
