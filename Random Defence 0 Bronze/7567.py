# Authored by : marigold2003
# Date : 2026-12-23
# Link : https://www.acmicpc.net/problem/7567


import sys

input = sys.stdin.readline


# [Summary] 그릇

# 그릇은 10cm이다.
# 포개지면 5cm만 늘어난다.
# 쌓인 그릇의 높이를 구하시오.


def main() -> None:

    # [Ideas]

    # 스택.......은 아니고. 뭐라는거야.
    # 이거는 입력을 쭉 읽으면 된다.
    # groupby를 한번 써볼까?

    ##########

    from itertools import groupby

    data = input().rstrip()

    result = 0
    for _, group in groupby(data):
        result += len(list(group)) * 5 + 5

    print(result)

    ##########

    return


# [Review]

# groupby가 기억이 날랑말랑하네. 날랑~ 말랑.


if __name__ == "__main__":
    main()
