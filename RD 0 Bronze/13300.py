# Authored by : marigold2003
# Date : 2026-12-20
# Link : https://www.acmicpc.net/problem/13300


import sys

input = sys.stdin.readline


# [Summary] 방 배정

# 1학년부터 6학년까지, 남자와 여자가 있다.
# 한 방에 들어갈 수 있는 인원은 정해지며, 학년별로 성별별로 분리되어야 한다.
# 이때, 최소 몇 방이 필요한지 구하시오.


def main() -> None:

    # [Ideas]

    # 0은 여자고 1은 남자다.
    # 학년별 성별별로 카운트해서 올림법칙 해주면 될듯.

    ##########

    N, K = map(int, input().split())

    girls = [0] * 7
    boys = [0] * 7

    for i in range(N):
        S, Y = map(int, input().split())

        if S == 0:
            girls[Y] += 1
        else:
            boys[Y] += 1

    result = sum(map(lambda x: (x + K - 1) // K, girls))
    result += sum(map(lambda x: (x + K - 1) // K, boys))

    print(result)

    ##########

    return


# [Review]

# 뭔가 map과 lambda에 좀 익숙해진 느낌도 들고.


if __name__ == "__main__":
    main()
