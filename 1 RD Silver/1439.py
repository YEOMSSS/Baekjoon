# Authored by : marigold2003
# Date : 2026-12-06
# Link : https://www.acmicpc.net/problem/1439


import sys

input = sys.stdin.readline


# [Summary] 뒤집기

# 0과 1로만 이뤄진 문자열이 있다.
# 연속된 숫자 영역을 뒤집을 수 있다.
# 모두 같은 숫자로 만들기 위한 최소 뒤집기 횟수를 출력하시오.


def main() -> None:

    # [Ideas]

    # 영역을 세면 되는것이지.
    # 둘 중에 더 작은 걸로 선택하면 그만 아님?

    # 10101 을 두번에 끝낼수있고
    # 101010은 세번은 뒤집어야하지. 예외 없는듯?

    ##########

    from itertools import groupby

    string = input().rstrip()
    print(len(list(groupby(string))) // 2)

    ##########

    return


# [Review]

# 영역 묶음의 수 //2 아니냐?


if __name__ == "__main__":
    main()
