# Authored by : marigold2003
# Date : 2027-01-01
# Link : https://www.acmicpc.net/problem/2630


import sys

input = sys.stdin.readline


# [Summary] 색종이 만들기

# 색종이를 자르는데, 정가운데에 십자로만 자를 수 있다.
# 파란색과 흰색이 전부 분리되도록 잘랐을 때
# 각각 몇 장씩 나오는지 구하시오.


def main() -> None:

    # [Ideas]

    # 이거 판정을 어떻게 해야 되냐? 재귄가?
    # 분할정복 느낌으로 하면 될 거 같긴 한데. 하도 오래돼서

    ##########

    N = int(input())
    board = [list(map(int, input().split())) for _ in range(N)]

    white = 0
    blue = 0

    def recursion(r, c, size):
        nonlocal white, blue

        color = board[r][c]

        for nr in range(r, r + size):
            for nc in range(c, c + size):

                if color != board[nr][nc]:
                    half = size // 2
                    recursion(r, c, half)
                    recursion(r + half, c, half)
                    recursion(r, c + half, half)
                    recursion(r + half, c + half, half)
                    return

        if color == 0:
            white += 1
        else:
            blue += 1

    recursion(0, 0, N)

    print(white)
    print(blue)

    ##########

    return


# [Review]

# 분할정복 왤케 손에안익냐
# 실랜디가 부족하다.


if __name__ == "__main__":
    main()
