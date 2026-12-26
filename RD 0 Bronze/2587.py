# Authored by : marigold2003
# Date : 2026-12-04
# Link : https://www.acmicpc.net/problem/2587


import sys

input = sys.stdin.readline


# [Summary] 대표값2

# 다섯 개의 자연수가 주어질 때 이들의 평균과 중앙값을 출력하시오.


def main() -> None:

    # [Ideas]

    # 다 더해서 5로 나누면 평균.
    # 정렬하고 가운데 뽑으면 중앙값.

    # 심지어 평균이 자연수임이 보장되네.

    ##########

    nums = [int(input()) for _ in range(5)]

    print(sum(nums) // 5)
    print(sorted(nums)[2])

    ##########

    return


# [Review]

# 날로 먹고 빨리 시험공부 하러 갑시다


if __name__ == "__main__":
    main()
