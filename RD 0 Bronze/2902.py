# Authored by : marigold2003
# Date : 2026-12-21
# Link : https://www.acmicpc.net/problem/2902


import sys

input = sys.stdin.readline


# [Summary] KMP는 왜 KMP일까?

# Knuth-Morris-Pratt가 들어오면
# KMP의 느낌으로 출력하면 된다.


def main() -> None:

    # [Ideas]

    # 그니까, CYK 같은 거 아니냐?
    # 앞자리만 떼오자. 하이픈을 찾으면 된다.
    # 첫글자, 하이픈 뒷글자를 모으면 됨.

    ##########

    # data = input().rstrip()
    # indices = [i + 1 for i, d in enumerate(data) if d == "-"]

    # print(data[0], end="")
    # for i in indices:
    #     print(data[i], end="")

    ##########

    names = list(input().split("-"))
    firsts = [name[0] for name in names]
    print("".join(firsts))

    ##########

    return


# [Review]

# CYK는 누구 이름이더라... 기억이 안 나네.


if __name__ == "__main__":
    main()
