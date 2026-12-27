# Authored by : marigold2003
# Date : 2026-12-25
# Link : https://www.acmicpc.net/problem/1919


import sys

input = sys.stdin.readline


# [Summary] 애너그램 만들기

# 두 영어 단어가 철자의 순서를 뒤바꾸어 같아질 수 있다 = 애너그램 관계

# 두 단어가 서로 애너그램 관계에 있도록 만들기 위해서
# 제거해야 하는 최소 개수의 문자 수를 구하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 안 겹치는 걸 다 지워야 한다는 거지.
    # 일단 겹치는 걸 다 세 주는 게 중요하다.
    # Counter를 쓸까 싶기도 하네. 한번 해볼까.

    ##########

    from collections import Counter

    str1 = Counter(input().rstrip())
    str2 = Counter(input().rstrip())

    # result = 0
    # for ch in "abcdefghijklmnopqrstuvwxyz":
    #     # result += max(str1[ch], str2[ch]) - min(str1[ch], str2[ch])
    #     result += abs(str1[ch] - str2[ch])
    # print(result)

    # Counter는 집합 연산이 가능하다.
    # print(sum((str1 - str2).values()) + sum((str2 - str1).values()))
    print(sum((str1 | str2).values()) - sum((str1 & str2).values()))

    ##########

    return


# [Review]

# 풀이가 엄청 많을 거 같은 문제긴 하네.
# Counter 다루는 연습에는 최고인 것 같다.


if __name__ == "__main__":
    main()
