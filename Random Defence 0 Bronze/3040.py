# Authored by : marigold2003
# Date : 2026-12-24
# Link : https://www.acmicpc.net/problem/00000000000000000000000000


import sys

input = sys.stdin.readline


# [Summary] 백설 공주와 일곱 난쟁이

# 아홉 개의 수 중 합이 100이 되는 일곱 개의 수를 찾으시오.


def main() -> None:

    # [Ideas]

    # 이거는 뭐, 브루트포스 해야겠지?
    # combinations로 조합을 뽑자.

    ##########

    from itertools import combinations

    data = [int(input()) for _ in range(9)]
    combs = combinations(range(9), 7)
    for comb in combs:
        if sum(data[i] for i in comb) == 100:
            print("\n".join(map(str, [data[i] for i in comb])))

    ##########

    return


# [Review]

# 우리에겐 itertools.combinations가 있다.


if __name__ == "__main__":
    main()
