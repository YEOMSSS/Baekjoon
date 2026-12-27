# Authored by : marigold2003
# Date : 2026-12-25
# Link : https://www.acmicpc.net/problem/14235


import sys

input = sys.stdin.readline


# [Summary] 크리스마스 선물

# 0을 만날 때마다 가진 가장 비싼 선물을 준다.
# 만약 줄 선물이 없다면 -1을 준다.
# 0이 아니라면, 거기 있는 선물들을 보충한다.
# 준 선물을 준 순서대로 출력하시오.


def main() -> None:

    # [Ideas]

    # 메리 크리스마스 새끼들아, 힙을 알려주마

    ##########

    from heapq import heappop, heappush

    N = int(input())

    max_heap = []
    for _ in range(N):
        c, *data = map(int, input().split())

        if c == 0:
            if max_heap:
                print(-heappop(max_heap))
            else:
                print(-1)
                continue

        for d in data:
            heappush(max_heap, -d)

    ##########

    return


# [Review]

# 메리 크리스마스.
# 한 문제는 나를 위하여


if __name__ == "__main__":
    main()
