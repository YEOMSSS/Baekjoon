# Authored by : marigold2003
# Date : 2026-12-16
# Link : https://www.acmicpc.net/problem/2953


import sys

input = sys.stdin.readline


# [Summary] 나는 요리사다

# 각 참가자가 얻은 평가 점수가 주어졌을 때,
# 우승자와 그의 점수를 구하는 프로그램을 작성하시오.
# 참가자는 5명이다.


def main() -> None:

    # [Ideas]

    # sum을 쓰면서 한번에 그 인덱스도 뽑아낼 수 없을까?

    ##########

    # 받을때부터 sum으로 합치기
    data = [sum(map(int, input().split())) for _ in range(5)]

    # enumerate로 인덱스 묶어주고 max는 뒤에있는 data만 사용
    winner, max_score = max(enumerate(data, start=1), key=lambda x: x[1])

    print(winner, max_score)

    ##########

    return


# [Review]

# 아, 그래 이거지!!
# 근데 당신 내일 시험이라니까요?


if __name__ == "__main__":
    main()
