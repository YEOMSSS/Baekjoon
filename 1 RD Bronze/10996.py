# Authored by : marigold2003
# Date : 2026-12-24
# Link : https://www.acmicpc.net/problem/10996


import sys

input = sys.stdin.readline


# [Summary] 별 찍기 - 21

# 4
# * *
#  * *
# * *
#  * *
# * *
#  * *
# * *
#  * *


def main() -> None:

    # [Ideas]

    # 1이면 출력이 그냥 *인게 아니라 * 하고 밑에 공백이 있는거네.

    ##########

    N = int(input())

    table = []
    for _ in range(N):
        row = "* " * (N >> 1) + "*" * (N & 1)
        table.append(row)
        row = " *" * (N >> 1)
        table.append(row)

    print("\n".join(table))

    ##########

    return


# [Review]

# 비트마스크 연습이나 해 볼까.


if __name__ == "__main__":
    main()
