# Authored by : marigold2003
# Date : 2026-12-31
# Link : https://www.acmicpc.net/problem/18884


import sys

input = sys.stdin.readline


# [Summary] New Year and Naming

# 자축인묘진사오미신유술해
# 갑을병정무기경신임계

# 이거를 입력되는 것들을 가지고 구현하시오.


def main() -> None:

    # [Ideas]

    # 제대로 이해한 거 맞겠지?
    # 그냥 나머지연산 굴리면 된다.

    ##########

    N, M = map(int, input().split())
    nList = list(input().split())
    mList = list(input().split())

    T = int(input())
    for _ in range(T):
        year = int(input())
        print(nList[year % N - 1] + mList[year % M - 1])

    ##########

    return


# [Review]

# 2027 정미년 새해 복 많이 받으세요


if __name__ == "__main__":
    main()
