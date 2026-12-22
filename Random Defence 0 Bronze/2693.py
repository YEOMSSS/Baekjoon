# Authored by : marigold2003
# Date : 2026-12-22
# Link : https://www.acmicpc.net/problem/2693


import sys

input = sys.stdin.readline


# [Summary] N번째 큰 수

# 배열 A가 주어졌을 때, N번째 큰 값을 출력하는 프로그램을 작성하시오.
# 배열 A의 크기는 항상 10이고, 자연수만 가지고 있다. N은 항상 3이다.


def main() -> None:

    # [Ideas]

    # 정렬하고 [2]출력

    ##########

    N = int(input())
    for _ in range(N):
        data = list(map(int, input().split()))
        print(sorted(data, reverse=True)[2])

    ##########

    return


# [Review]

# 마감기한내일모레!!


if __name__ == "__main__":
    main()
