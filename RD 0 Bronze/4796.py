# Authored by : marigold2003
# Date : 2026-12-20
# Link : https://www.acmicpc.net/problem/4796


import sys

input = sys.stdin.readline


# [Summary] 캠핑

# 캠핑장을 연속하는 P일 중, L일동안만 사용할 수 있다.
# 강산이는 이제 막 V일짜리 휴가를 시작했다.
# 강산이가 캠핑장을 최대 며칠동안 사용할 수 있을까? (1 < L < P < V)


def main() -> None:

    # [Ideas]

    # 문제가 비문학을 한줄요약해줬다니까요?
    # 일단 P일로 영역을 나누고 그만큼 L일을 곱하면 되지.
    # 여기서 포인트는 남는 부분인 것이다.
    # 남는 날짜보다 L이 크면 남는 날짜를 더하고, 아니면 L을 선택.

    ##########

    case = 0
    while True:
        case += 1

        L, P, V = map(int, input().split())
        if not L + P + V:
            return

        print(f"Case {case}: ", end="")
        print((V // P) * L + min(V % P, L))

    ##########

    return


# [Review]

# 수식을 대충대충 써주자.


if __name__ == "__main__":
    main()
