# Authored by : marigold2003
# Date : 2026-12-12
# Link : https://www.acmicpc.net/problem/1267


import sys

input = sys.stdin.readline


# [Summary] 핸드폰 요금

# 영식 요금제는 30초마다 10원씩 청구된다.
# 이 말은 만약 29초 또는 그 보다 적은 시간 통화를 했으면 10원이 청구된다.
# 만약 30초부터 59초 사이로 통화를 했으면 20원이 청구된다.

# 민식 요금제는 60초마다 15원씩 청구된다.
# 이 말은 만약 59초 또는 그 보다 적은 시간 통화를 했으면 15원이 청구된다.
# 만약 60초부터 119초 사이로 통화를 했으면 30원이 청구된다.

# 동호가 저번 달에 새악대로 T 통신사를 이용할 때
# 통화 시간 목록이 주어지면 어느 요금제를 사용 하는 것이 저렴한지 출력하시오.


def main() -> None:

    # [Ideas]

    # //로 잘 계산하면 될 듯.

    ##########

    N = int(input())
    data = list(map(int, input().split()))

    Y = 0
    M = 0

    for d in data:
        Y += (d // 30 + 1) * 10
        M += (d // 60 + 1) * 15

    if Y > M:
        print("M", M)
    elif Y == M:
        print("Y M", Y)
    else:
        print("Y", Y)

    ##########

    return


# [Review]

# 뭔가 오래걸리네, 쓸데없이


if __name__ == "__main__":
    main()
