# Authored by : marigold2003
# Date : 2026-12-29
# Link : https://www.acmicpc.net/problem/10867


import sys

input = sys.stdin.readline


# [Summary] 제목

# N개의 정수가 주어진다.
# 이때, N개의 정수를 오름차순으로 정렬하는 프로그램을 작성하시오.
# 같은 정수는 한 번만 출력한다.


def main() -> None:

    # [Ideas]

    # set에 넣다빼면 되는 문제구만.

    ##########

    N = int(input())
    nums = list(set(map(int, input().split())))

    print(*sorted(nums))

    ##########

    return


# [Review]

# 정렬이 진짜 난이도 매기기 애매하긴 하구만.


if __name__ == "__main__":
    main()
