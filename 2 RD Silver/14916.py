# Authored by : marigold2003
# Date : 2026-12-28
# Link : https://www.acmicpc.net/problem/14916


import sys

input = sys.stdin.readline


# [Summary] 거스름돈

# 손님이 2원짜리와 5원짜리로만 거스름돈을 달라고 한다.
# 2원짜리 동전과 5원짜리 동전은 무한정 많이 가지고 있다.
# 동전의 개수가 최소가 되도록 거슬러 주어야 한다.
# 거스름돈이 n인 경우, 최소 동전의 개수가 몇 개인지 알려주는 프로그램을 작성하시오.
# 거슬러 줄 수 없으면 -1을 출력한다.


def main() -> None:

    # [Ideas]

    # 그리디 아님? 일단 5로 다 던져주면 되잖.......
    # 아니다. 6은 2+2+2로만 표현이 가능하네.
    # dp구나, 이거?

    # 근데 솔직히 그리디 구현으로 할 수 있긴 하겠네.
    # 5로 털 수 있을 만큼 턴 다음에 하면 되긴 한다.
    # 어차피 14원부터만 따로 처리해주면 되니까.

    # 그래도 dp재활 한다고 생각하고 풀어봅시다.
    # 아, dp를 14원까지만 만들면 되겠네?

    ##########

    N = int(input())

    dp = [0] * (15)
    dp[1] = 999999
    dp[2] = 1
    dp[3] = 999999
    dp[4] = 2

    for i in range(5, 15):
        dp[i] = min(dp[i - 5] + 1, dp[i - 2] + 1)

    result = 0
    if N >= 15:
        result += (N - 10) // 5

    # 14원까지의 짤짤이 털어주기.
    # 15보다 큰 N이었다면 항상 10~14만 확인한다.
    result += dp[N - result * 5]

    print(result if not result == 999999 else -1)

    ##########

    return


# [Review]

# 이거 뭐 어떻게 풀린거냐?
# 뒷걸음질로 쥐잡았네


if __name__ == "__main__":
    main()
