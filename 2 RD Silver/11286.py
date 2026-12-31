# Authored by : marigold2003
# Date : 2026-12-31
# Link : https://www.acmicpc.net/problem/11286


import sys

input = sys.stdin.readline


# [Summary] 절댓값 힙

# 배열에서 절댓값이 가장 작은 값을 출력하고, 그 값을 배열에서 제거한다.
# 절댓값이 가장 작은 값이 여러개일 때는, 가장 작은 수를 출력하고, 그 값을 배열에서 제거한다.


def main() -> None:

    # [Ideas]

    # 절댓값이 최소인게 여러개면 음수 우선으로 꺼내라는 건데.
    # 이거 어떻게 해야 되지?
    # 음수가 들어온 걸 기록해 둬야 하나?
    # 오, 힙을 두 개 굴리면 되는거같기도 하고?

    # 배열이 비었으면 0이고.

    ##########

    from heapq import heappop, heappush

    pHeap = []
    nHeap = []

    N = int(input())
    for _ in range(N):
        comm = int(input())

        if comm == 0:
            if not pHeap and not nHeap:
                print(0)
                continue

            if not pHeap:
                print(-heappop(nHeap))
                continue

            if not nHeap:
                print(heappop(pHeap))
                continue

            if pHeap[0] < nHeap[0]:
                print(heappop(pHeap))
            else:
                print(-heappop(nHeap))

        else:
            if comm > 0:
                heappush(pHeap, comm)
            else:
                heappush(nHeap, -comm)

    ##########

    return


# [Review]

# 머리 좀 썼다잉
# 진짜 조금


if __name__ == "__main__":
    main()
