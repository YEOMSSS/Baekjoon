# Authored by : marigold2003
# Date : 2026-12-21
# Link : https://www.acmicpc.net/problem/10833


import sys

input = sys.stdin.readline


# [Summary] 사과

# 모든 경우의 나머지의 합을 구하시오.


def main() -> None:

    # [Ideas]

    # 어차피 다 순서대로 들어와서 편하긴하네

    ##########

    N = int(input())
    total = 0
    for _ in range(N):
        A, B = map(int, input().split())
        total += B % A

    print(total)

    ##########

    return


# [Review]

# %를 이용하자.


if __name__ == "__main__":
    main()
