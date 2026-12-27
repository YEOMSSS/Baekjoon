# Authored by : marigold2003
# Date : 2026-12-19
# Link : https://www.acmicpc.net/problem/17256


import sys

input = sys.stdin.readline


# [Summary] 달달함이 넘쳐흘러

# 케이크 수는 자연수 x, y, z로 이루어진 순서쌍이다.
# 세 자연수가 각각 상대 케이크 수와 같다면 두 케이크 수는 같다.
# a 🍰 b = (a.z + b.x, a.y × b.y, a.x + b.z) 로 정의한다.

# 케이크 수 a, c 가 주어졌을 때, 다음을 만족하는 케이크 수 b를 계산하자.
# a 🍰 b = c


def main() -> None:

    # [Ideas]

    # 거꾸로 뒤집으면 어떻게 해야하지?
    # a.z + b.x = c.x
    # a.y * b.y = c.y
    # a.x + b.z = c.z

    # 이걸 각각 이항해서 b를 구하도록 하자.

    ##########

    ax, ay, az = map(int, input().split())
    cx, cy, cz = map(int, input().split())

    bx = cx - az
    by = cy // ay
    bz = cz - ax

    print(bx, by, bz)

    ##########

    return


# [Review]

# 뭐야, 별거 아니구만!
# 나는 메이저 리비전이다.


if __name__ == "__main__":
    main()
