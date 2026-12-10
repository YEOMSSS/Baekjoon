# Authored by : marigold2003
# Date : 2026-12-10
# Link : https://www.acmicpc.net/problem/13458


import sys

input = sys.stdin.readline


# [Summary] 시험 감독

# 시험장마다 총감독관은 최소 1명씩 있어야 하며, 부감독관은 많아도 된다.
# 모든 시험장을 커버하는 최소 인원수를 구하시오.


def main() -> None:

    # [Ideas]

    # 일단 총감독관을 하나씩 빼주고
    # 남은걸 부감독관 커버양으로 나누면 된다.

    ##########

    N = int(input())
    peoples = list(map(int, input().split()))
    B, C = map(int, input().split())

    result = 0
    for p in peoples:
        p -= B
        result += 1

        if p <= 0:
            continue
        result += (p + C - 1) // C

    print(result)

    ##########

    return


# [Review]

# 오직 1명이 있어야 한다는 걸 잘 이해해야함.
# 왤케 꼽지, 예제 보고 알았네
# 올림법칙도 써야되는거같은디?


if __name__ == "__main__":
    main()
