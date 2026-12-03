# Authored by : marigold2003
# Date : 2026-12-03
# Link : https://www.acmicpc.net/problem/10156


import sys

input = sys.stdin.readline


# [Summary] 과자

# 과자 가격, 사야하는 개수, 가진 돈이 주어진다.
# 모자란 돈을 출력하시오.


def main() -> None:

    # [Ideas]

    # 받아서, 곱하고, 빼자.
    # 안모자를수도 있겠네.

    ##########

    # 가격, 개수, 가진 돈
    K, N, M = map(int, input().split())
    result = K * N - M

    print(result if result > 0 else 0)

    ##########

    return


# [Review]

# 이런 문제만 풀고 먹고살면 얼마나 좋겠냐


if __name__ == "__main__":
    main()
