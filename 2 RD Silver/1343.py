# Authored by : marigold2003
# Date : 2026-12-30
# Link : https://www.acmicpc.net/problem/1343


import sys

input = sys.stdin.readline


# [Summary] 폴리오미노

# AAAA와 BB가 있다.
# 이것만을 이용해서 이제 .와 X로 이루어진 보드판의 X를 전부 덮으려고 한다.
# 겹치지 않아야 한다. 폴리오미노로 모두 덮은 보드판을 출력하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 보드판의 높이가 1이구나.
    # 그럼 X가 짝수개 연속인지만 판정하고
    # 4로 나눠서 A로 먼저 덮고 남는거 B로 채우기.

    # 그리고 홀수가 나오는 순간 -1을 출력하고 return.
    # 뭔가 groupby를 쓸 수 있을 거 같지 않음?

    ##########

    # from itertools import groupby

    # data = list(input().rstrip())
    # result = ""
    # for ch, group in groupby(data):
    #     count = len(list(group))
    #     if ch == ".":
    #         result += "." * count
    #         continue
    #     if count % 2 == 1:
    #         print(-1)
    #         return

    #     result += "AAAA" * (count // 4) + "BB" * (count % 4 != 0)

    # print(result)

    data = input().rstrip().replace("XXXX", "AAAA").replace("XX", "BB")
    print(-1 if "X" in data else data)

    ##########

    return


# [Review]

# 역시 알아 두면 좋은 groupby
# 은근히 쓸모가 많으시다니까?

# 그런데 짜잔, replace가 더 적합했습니다.


if __name__ == "__main__":
    main()
