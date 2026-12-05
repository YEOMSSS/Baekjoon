# Authored by : marigold2003
# Date : 2026-12-05
# Link : https://www.acmicpc.net/problem/2108


import sys

input = sys.stdin.readline


# [Summary] 통계학

# N개의 정수가 입력된다.
# 산술평균, 중앙값, 최빈값, 범위를 출력하시오.
# 평균은 첫째자리에서 반올림하고,
# N은 홀수여서 중앙값이 보장되며,
# 최빈값이 여러개면 두번째로 작은 값을 출력한다.


def main() -> None:

    # [Ideas]

    # 평균, 중앙값, 범위는 뭐 아무 문제 없고.
    # 최빈값은... 카운팅 하면 되나?
    # Counter를 사용해야겠다.

    ##########

    from collections import Counter

    N = int(input())
    nums = [int(input()) for _ in range(N)]
    nums.sort()

    print(round(sum(nums) / N))

    print(nums[N // 2])

    cnts = sorted(Counter(nums).items(), key=lambda x: (-x[1], x[0]))
    if len(cnts) > 1 and cnts[0][1] == cnts[1][1]:
        print(cnts[1][0])
    else:
        print(cnts[0][0])

    print(nums[-1] - nums[0])

    ##########

    return


# [Review]

# 내일부터는 진짜로 시험공부 시작이다.
# 더 이상 물러설 곳이 없다.


if __name__ == "__main__":
    main()
