# Authored by : marigold2003
# Date : 2026-12-31
# Link : https://www.acmicpc.net/problem/2217


import sys

input = sys.stdin.readline


# [Summary] 로프

# 로프를 병렬로 연결하면 각 로프에 중량이 동일하게 나눠진다.
# 로프의 두께는 전부 달라 각각 최대 중량이 다르다.

# 로프의 정보가 주어졌을 때 이 로프들을 이용해 들어올릴 수 있는
# 최대 중량을 출력하시오.


def main() -> None:

    # [Ideas]

    # 직관적인데? 최솟값에 로프개수 곱하면 되는거 아님?
    # 잠깐만... 최솟값은 아닐 수도 있네. 1 100일때 2가 아니라 100일거아니야.

    # 그냥 다 해볼까?
    # 작은거부터 쭉 정렬하는거지.
    # 아니야, 큰거부터 정렬하고 자기 인덱스랑 곱하면 되겠네.

    ##########

    N = int(input())
    ropes = [int(input()) for _ in range(N)]
    ropes.sort(reverse=True)

    result = max(map(lambda x: (x[0] + 1) * x[1], enumerate(ropes)))
    print(result)

    ##########

    return


# [Review]

# map이랑 lambda에 조금씩 익숙해져 가는 것 같기도 하고?
# 아닌 것 같기도 하고?

# 파이썬식 사고가 되는 것 같기도 하고?
# 아닌가?


if __name__ == "__main__":
    main()
