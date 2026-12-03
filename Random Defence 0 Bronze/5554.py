# Authored by : marigold2003
# Date : 2026-12-03
# Link : https://www.acmicpc.net/problem/5554


import sys

input = sys.stdin.readline


# [Summary] 심부름 가는 길

# 네 번의 입력이 초 단위로 주어진다.
# 총합을 분, 초 단위로 변경해 출력하시오.


def main() -> None:

    # [Ideas]

    # 다 더하고 60으로 나누지 뭐.

    ##########

    total = 0
    for _ in range(4):
        total += int(input())

    print(total // 60)
    print(total % 60)

    ##########

    return


# [Review]

# mod연산자 오랜만에쓰는거같냐 왜이렇게


if __name__ == "__main__":
    main()
