# Authored by : marigold2003
# Date : 2026-12-21
# Link : https://www.acmicpc.net/problem/3460


import sys

input = sys.stdin.readline


# [Summary] 이진수

# 양의 정수 n이 들어오면
# 이진수로 바꿨을 때 1의 위치를 모두 찾는 프로그램을 짜보자.
# 최하위 비트의 위치는 0으로 한다.


def main() -> None:

    # [Ideas]

    # bin() 쓰면 되는거였던가

    ##########

    T = int(input())
    for _ in range(T):
        N = bin(int(input()))[:1:-1]

        result = []
        for i, n in enumerate(N):
            if n == "1":
                result.append(i)

        print(*result)

    ##########

    return


# [Review]

# bin을 하도 오랜만에 쓰니까..


if __name__ == "__main__":
    main()
