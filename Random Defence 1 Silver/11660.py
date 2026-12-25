# Authored by : marigold2003
# Date : 2026-12-25
# Link : https://www.acmicpc.net/problem/11660


import sys

input = sys.stdin.readline


# [Summary] 구간 합 구하기 5

# N×N개의 수가 N×N 크기의 표에 채워져 있다.
# 네 개의 정수 x1, y1, x2, y2 가 주어지며,
# (x1, y1)부터 (x2, y2)의 합을 구해 출력하라.


def main() -> None:

    # [Ideas]

    # 격자배열로 누적합을 구현하라는 거지.
    # 어떻게 하더라? 입력받은대로 일단 가보자고.
    # 일단 행마다 누적합 구하는 건 어렵지 않고.
    # 열을 어떤 식으로 해야되더라? 입력된거에 그 위에걸 더하면 된다.

    # 아니면 뭐, 그냥 들어오는대로 왼쪽이랑 위를 더하고 자신까지 더하면 되겠네.
    # 아니지 아니지 여기서 겹치는 부분은 빼줘야한다. 뭘로 구현할까?

    ##########

    N, M = map(int, input().split())

    table = [[0] * (N + 1)]

    for _ in range(N):
        table.append([0])
        row = [0]
        for i, n in enumerate(map(int, input().split())):
            row.append(row[-1] + n)
            table[-1].append(table[-2][i + 1] + row[-1])

    for _ in range(M):
        x1, y1, x2, y2 = map(int, input().split())
        print(
            table[x2][y2]
            - table[x1 - 1][y2]
            - table[x2][y1 - 1]
            + table[x1 - 1][y1 - 1]
        )

    ##########

    return


# [Review]

# 그래 뭐... 대충 이런 식으로 했던 거 같긴 하네.


if __name__ == "__main__":
    main()
