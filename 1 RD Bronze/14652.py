# Authored by : marigold2003
# Date : 2026-12-15
# Link : https://www.acmicpc.net/problem/14652


import sys

input = sys.stdin.readline


# [Summary] 나는 행복합니다~

# 좌석번호가 주어질 때 행열좌표로 바꾸시오.


def main() -> None:

    # [Ideas]

    # 행길이로 나누면 되는 거 아니냐.

    ##########

    N, M, data = map(int, input().split())

    print(data // M, data % M)

    ##########

    return


# [Review]

# 이게 맞는거 같은데?
# 내일 모레 시험이다.


if __name__ == "__main__":
    main()
