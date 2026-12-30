# Authored by : marigold2003
# Date : 2026-12-23
# Link : https://www.acmicpc.net/problem/1357


import sys

input = sys.stdin.readline


# [Summary] 뒤집힌 덧셈

# Rev(X)를 X의 모든 자리수를 역순으로 만드는 함수다.
# Rev(Rev(X) + Rev(Y))를 구하시오.


def main() -> None:

    # [Ideas]

    # 문자열로 취급합시다.

    ##########

    X, Y = input().split()
    print(int(str(int(X[::-1]) + int(Y[::-1]))[::-1]))

    ##########

    return


# [Review]

# 구현을 간단하게. 너무 욱여넣었다 싶기도 하지만 이게 맞어


if __name__ == "__main__":
    main()
