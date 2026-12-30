# Authored by : marigold2003
# Date : 2026-12-29
# Link : https://www.acmicpc.net/problem/2161


import sys

input = sys.stdin.readline


# [Summary] 카드1

# 1번 카드가 제일 위에, N번 카드가 제일 아래인 상태로 순서대로 카드가 놓여 있다.
# 이걸 반복한다. 제일 위에 있는 카드를 바닥에 버린다.
# 그 다음, 제일 위에 있는 카드를 제일 아래에 있는 카드 밑으로 옮긴다.

# N이 주어졌을 때, 버린 카드들을 순서대로 출력하고,
# 마지막에 남게 되는 카드를 출력하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # N은 1000 이하다. 시뮬레이션.
    # queue를 만들면 되겠군.

    ##########

    from collections import deque

    N = int(input())
    nQueue = deque(range(1, N + 1))

    result = []
    while nQueue:
        result.append(nQueue.popleft())
        nQueue.rotate(-1)

    print(*result)

    ##########

    return


# [Review]

# deque와 rotate에 대하여.
# 기본적인 큐 구현 문제다.


if __name__ == "__main__":
    main()
