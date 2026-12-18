# Authored by : marigold2003
# Date : 2026-12-18
# Link : https://www.acmicpc.net/problem/1075


import sys

input = sys.stdin.readline


# [Summary] 나누기

# 정수 N의 가장 뒤 두 자리를 적절히 바꿔서 N을 F로 나누어 떨어지게 만들려고 한다.
# 만약 가능한 것이 여러 가지이면, 뒤 두 자리를 가능하면 작게 만들려고 한다


def main() -> None:

    # [Ideas]

    # 와 구현할 생각하고있었는데
    # ㅅㅂ브루트포스였다고?

    ##########

    N = int(input()) // 100 * 100
    P = int(input())

    for i in range(100):
        if (N + i) % P == 0:
            print(f"{i:02d}")
            break

    ##########

    return


# [Review]

# 가끔은 초심으로 돌아가야 한다.


if __name__ == "__main__":
    main()
