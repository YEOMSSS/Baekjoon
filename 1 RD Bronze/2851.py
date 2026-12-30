# Authored by : marigold2003
# Date : 2026-12-30
# Link : https://www.acmicpc.net/problem/2851


import sys

input = sys.stdin.readline


# [Summary] 슈퍼 마리오

# 슈퍼 마리오는 버섯을 처음부터 나온 순서대로 집으려고 한다.
# 하지만, 모든 버섯을 집을 필요는 없고 중간에 중단할 수 있다.
# 마리오는 받은 점수의 합을 최대한 100에 가깝게 만들려고 한다.
# 마리오가 얻은 점수를 출력하시오.


def main() -> None:

    # [Ideas]

    # 100을 딱 넘는 순간에 하나 더 가보고 비교하면 된다.

    ##########

    mush = [int(input()) for _ in range(10)]

    result = 0
    for n in mush:
        result += n
        if result > 100:
            break

    if abs(result - 100) > abs(result - 100 - n):
        result -= n

    print(result)

    ##########

    return


# [Review]

# 이얏호우 잇 후우~ 후아 얏 하 얏후 얏 얏후


if __name__ == "__main__":
    main()
