# Authored by : marigold2003
# Date : 2026-12-28
# Link : https://www.acmicpc.net/problem/2740


import sys

input = sys.stdin.readline


# [Summary] 행렬 곱셈

# N*M크기의 행렬 A와 M*K크기의 행렬 B가 주어졌을 때,
# 두 행렬을 곱하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 아 행렬곱셈 어떻게 하더라? 선대수할때 배웠는데.
    # 곱한 행렬의 (i,j)는 A의 i행과 B의 j행을 각각 짝지어 곱한것들의 합이 된다.
    # 구현해봅시다. 행렬은 세로x가로 행렬로 표현된다. 이게좀헷갈리네. RxC라는거잖아.

    ##########

    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    M, K = map(int, input().split())
    B = [list(map(int, input().split())) for _ in range(M)]

    C = [[0] * K for _ in range(N)]

    for c in range(K):
        for r in range(N):

            for i in range(M):
                C[r][c] += A[r][i] * B[i][c]

    for row in C:
        print(*row)

    ##########

    return


# [Review]

# 하도 오랜만에 보니까...
# 인덱스 다루는 문제다.


if __name__ == "__main__":
    main()
