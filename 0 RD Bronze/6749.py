# Authored by : marigold2003
# Date : 2026-12-13
# Link : https://www.acmicpc.net/problem/6749


import sys

input = sys.stdin.readline


# [Summary] Next in line

# 나이차이가 다 같은 셋이 있다.
# 둘째와 막내의 나이가 주어질 때 첫째의 나이를 구하시오.


def main() -> None:

    # [Ideas]

    # 차를 구해서 둘중큰놈에 더해서 출력

    ##########

    Y = int(input())
    M = int(input())

    print(M + M - Y)

    ##########

    return


# [Review]

# 내일 모레면 시험이다.


if __name__ == "__main__":
    main()
