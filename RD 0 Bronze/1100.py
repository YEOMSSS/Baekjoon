# Authored by : marigold2003
# Date : 2026-12-11
# Link : https://www.acmicpc.net/problem/1100


import sys

input = sys.stdin.readline


# [Summary] 하얀 칸

# 체스칸의 하얀 칸 위에 말이 몇 개 있는지 출력하시오.
# 좌측 상단 칸은 하얀색으로 시작한다.


def main() -> None:

    # [Ideas]

    # 이건 뭐 홀짝 구현인가
    # r, c가 둘 다 홀수거나 둘 다 짝수면 흰색 칸이다.

    ##########

    board = [input().rstrip() for _ in range(8)]

    result = 0
    for r in range(8):
        for c in range(8):

            if not r & 1 and c & 1:
                continue
            if r & 1 and not c & 1:
                continue

            if board[r][c] == "F":
                result += 1

    print(result)

    ##########

    return


# [Review]

# 비트마스크로 홀짝판정하는 것에 익숙해져 보자.


if __name__ == "__main__":
    main()
