# Authored by : marigold2003
# Date : 2026-12-27
# Link : https://www.acmicpc.net/problem/11004


import sys

input = sys.stdin.readline


# [Summary] K번째 수

# 수 N개짜리 배열 A가 들어온다.
# A를 오름차순 정렬했을 때,
# 앞에서부터 K번째 있는 수를 구하는 프로그램을 작성하시오.

# N <= 5M


def main() -> None:

    # [Ideas]

    # 어차피 퀵소트 아니냐? 구현보다 좋다!

    ##########

    N, K = map(int, input().split())
    A = sorted(list(map(int, input().split())))

    print(A[K - 1])

    ##########

    return


# [Review]

# 푼 사람이 많은 이유를 아는 사람: 💀💀💀


if __name__ == "__main__":
    main()
