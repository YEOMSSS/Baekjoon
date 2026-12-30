# Authored by : marigold2003
# Date : 2026-11-29
# Link : https://www.acmicpc.net/problem/8370


import sys

input = sys.stdin.readline


# [Summary] Plane

# 비즈니스석 열수 열당좌석수
# 이코노미석 열수 열당좌석수
# 다 합해서 몇석?


def main() -> None:

    # [Ideas]

    # 입력받고 계산해서 출력하자.

    ##########

    n1, k1, n2, k2 = map(int, input().split())

    print(n1 * k1 + n2 * k2)

    ##########

    return


# [Review]

# 빨리 3문제 채우고 잡시다.


if __name__ == "__main__":
    main()
