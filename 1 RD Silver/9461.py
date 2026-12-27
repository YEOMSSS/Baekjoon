# Authored by : marigold2003
# Date : 2026-12-04
# Link : https://www.acmicpc.net/problem/9461


import sys

input = sys.stdin.readline


# [Summary] 파도반 수열

# 파도반 수열 P(N)은 나선에 있는 정삼각형의 변의 길이이다.
# P(1)부터 P(10)까지 첫 10개 숫자는 1, 1, 1, 2, 2, 3, 4, 5, 7, 9이다.

# N이 주어졌을 때, P(N)을 구하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 딱 봐도 DP죠~
    # 1 1 1 2 2까지 집어넣은 다음부터 점화식이 나온다.
    # -1과 -5번째를 더한 게 자신이 됨. 맞는듯?
    # N이 100까지로 제한되니까 만들어두자.

    ##########

    dp = [0, 1, 1, 1, 2, 2]

    for i in range(6, 101):
        dp.append(dp[i - 1] + dp[i - 5])

    for _ in range(int(input())):
        N = int(input())
        print(dp[N])

    ##########

    return


# [Review]

# 그래도 dp는 dp다


if __name__ == "__main__":
    main()
