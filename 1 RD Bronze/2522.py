# Authored by : marigold2003
# Date : 2026-12-08
# Link : https://www.acmicpc.net/problem/2522


import sys

input = sys.stdin.readline


# [Summary] 별 찍기 - 12

# 3
#   *
#  **
# ***
#  **
#   *


def main() -> None:

    # [Ideas]

    # 그대로 구현하면 된다.
    # 띄어쓰기는 21012, 별은 12321

    ##########

    N = int(input())

    board = []
    for i in range(1, N + 1):
        row = " " * (N - i)
        row += "*" * (i)
        board.append(row)

    for row in board:
        print(row)
    for row in board[-2::-1]:
        print(row)

    ##########

    return


# [Review]

# 내일도 시험이라고??


if __name__ == "__main__":
    main()
