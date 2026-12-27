# Authored by : marigold2003
# Date : 2026-12-01
# Link : https://www.acmicpc.net/problem/27959


import sys

input = sys.stdin.readline


# [Summary] 초코바

# 100원짜리 동전이 N개 있다.
# M원짜리 초코바를 사 먹을 수 있을까?


def main() -> None:

    # [Ideas]

    # 100을 곱해서 비교하면 된다.

    ##########

    N, M = map(int, input().split())

    print("Yes" if N * 100 >= M else "No")

    ##########

    return


# [Review]

# 초코바나 하나 먹고 싶은 날이다.


if __name__ == "__main__":
    main()
