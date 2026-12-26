# Authored by : marigold2003
# Date : 2026-12-02
# Link : https://www.acmicpc.net/problem/30007


import sys

input = sys.stdin.readline


# [Summary] 라면 공식

# Wi = Ai(Xi - 1) + Bi


def main() -> None:

    # [Ideas]

    # 공식을 구현하자.

    ##########

    N = int(input())
    for _ in range(N):
        A, B, X = map(int, input().split())
        print(A * (X - 1) + B)

    ##########

    return


# [Review]

# 꼬불꼬불 꼬불꼬불 맛좋은 라면 라면이 있기에 세상 살맛나
# 하루에 열개라도 먹을 수 있어 후루룩 짭짭 후루룩 짭짭 맛좋은 라면


if __name__ == "__main__":
    main()
