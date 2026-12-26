# Authored by : marigold2003
# Date : 2026-12-09
# Link : https://www.acmicpc.net/problem/5565


import sys

input = sys.stdin.readline


# [Summary] 영수증

# 책 10권 가격의 합과
# 책 9권 각각의 가격이 주어진다.
# 나머지 1권의 가격을 출력하시오.


def main() -> None:

    # [Ideas]

    # 10개에서 9개를 빼면 된다.

    ##########

    total = int(input())
    rest = sum([int(input()) for _ in range(9)])

    print(total - rest)

    ##########

    return


# [Review]

# 다음주 화요일에 시험이니까
# 오늘 과제마감은 하는 편이 좋긴해


if __name__ == "__main__":
    main()
