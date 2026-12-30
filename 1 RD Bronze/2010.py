# Authored by : marigold2003
# Date : 2026-12-17
# Link : https://www.acmicpc.net/problem/2010


import sys

input = sys.stdin.readline


# [Summary] 플러그

# 멀티탭이 여러 개 있다.
# 콘센트는 하나다.
# 몇 개의 자리를 사용할 수 있는지 출력하시오.


def main() -> None:

    # [Ideas]

    # 아, 멀티탭을 이으면 한 자리는 못쓰게되는구만?

    ##########

    N = int(input())
    total = sum([int(input()) - 1 for _ in range(N)])

    print(total + 1)

    ##########

    return


# [Review]

# 아니면 다 더하고 그냥 멀티탭 개수만큼 뺀 다음에
# 1만 더 빼주는 게 더 효율적이긴 하지.

# 내일 시험.


if __name__ == "__main__":
    main()
