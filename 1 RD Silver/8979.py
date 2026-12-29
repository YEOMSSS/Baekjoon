# Authored by : marigold2003
# Date : 2026-12-29
# Link : https://www.acmicpc.net/problem/8979


import sys

input = sys.stdin.readline


# [Summary] 올림픽

# 금메달 수가 더 많은 나라
# 금메달 수가 같으면, 은메달 수가 더 많은 나라
# 금, 은메달 수가 모두 같으면, 동메달 수가 더 많은 나라

# 한 국가의 등수는 (자신보다 더 잘한 나라 수) + 1로 정의된다.
# 각 국가의 금, 은, 동메달 정보를 입력받아서,
# 어느 국가가 몇 등을 했는지 알려주는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 정렬이긴 한데? lambda로 처리하면 된다.
    # 딕셔너리로 만드는 게 좋으려나, 어떻게 하지 이거?
    # 아, 튜플 만들면 되네.

    # 근데 이러면 동점은 어떻게 하냐?
    # 어차피 동점이 있다면... 정렬할 필요도 없겠군.

    ##########

    N, K = map(int, input().split())
    nList = []
    for _ in range(N):
        nList.append(tuple(map(int, input().split())))

    nList.sort(key=lambda x: (-x[1], -x[2], -x[3]))

    same = 0
    prev = None
    for idx, n in enumerate(nList):
        if prev == n[1:]:
            same += 1
        else:
            same = 0
            prev = n[1:]

        if n[0] == K:
            print(idx - same + 1)
            return

    ##########

    return


# [Review]

# 미묘...
# 더 줄일 수 있을텐데.


if __name__ == "__main__":
    main()
