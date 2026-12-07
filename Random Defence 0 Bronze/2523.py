# Authored by : marigold2003
# Date : 2026-12-07
# Link : https://www.acmicpc.net/problem/2523


import sys

input = sys.stdin.readline


# [Summary] 별 찍기 - 13

# 3
# *
# **
# ***
# **
# *


def main() -> None:

    # [Ideas]

    # 12321이다.
    # 뽑고 뒤집던가 하자.

    ##########

    N = int(input())

    board = []
    for i in range(1, N + 1):
        board.append("*" * i)

    for row in board:
        print(row)
    for row in board[-2::-1]:
        print(row)

    ##########

    return


# [Review]

# 시험기간엔 확실히 바쁘긴 하네.


if __name__ == "__main__":
    main()
