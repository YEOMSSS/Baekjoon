# Authored by : marigold2003
# Date : 2026-12-20
# Link : https://www.acmicpc.net/problem/1159


import sys

input = sys.stdin.readline


# [Summary] 농구 경기

# 성의 첫 글자가 같은 선수 5명을 선발하려고 한다.
# 만약, 성의 첫 글자가 같은 선수가 5명보다 적다면,
# 상근이는 내일 있을 친선 경기를 기권하려고 한다.

# 상근이가 선수 다섯 명을 선발할 수 없는 경우에는 "PREDAJA" (따옴표 없이)를 출력한다.
# 선발할 수 있는 경우에는 가능한 성의 첫 글자를 사전순으로 공백없이 모두 출력한다.


def main() -> None:

    # [Ideas]

    # 딕셔너리 쓰라고 낸 문제인거 같죠?
    # 아니면 Counter는 어떨까? 이것도 괜찮아보이는데?

    from collections import Counter

    ##########

    N = int(input())
    nCounter = Counter()

    for _ in range(N):
        name = input().rstrip()
        nCounter[name[0]] += 1

    target = [n for n, c in sorted(nCounter.items()) if c >= 5]

    if not target:
        print("PREDAJA")
    else:
        print("".join(target))

    ##########

    return


# [Review]

# 상근아 월급루팡 하지마라


if __name__ == "__main__":
    main()
