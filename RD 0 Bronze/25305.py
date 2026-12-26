# Authored by : marigold2003
# Date : 2026-12-06
# Link : https://www.acmicpc.net/problem/25305


import sys

input = sys.stdin.readline


# [Summary] 커트라인

# 점수가 가장 높은 k명은 상을 받는다.
# 상을 받는 커트라인을 구하시오.


def main() -> None:

    # [Ideas]

    # 소팅이네요.

    ##########

    N, k = map(int, input().split())
    scores = list(map(int, input().split()))
    scores.sort(key=lambda x: -x)

    print(scores[k - 1])

    ##########

    return


# [Review]

# 님 내일 시험임;;;


if __name__ == "__main__":
    main()
