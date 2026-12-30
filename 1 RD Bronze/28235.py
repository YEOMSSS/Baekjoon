# Authored by : marigold2003
# Date : 2026-12-14
# Link : https://www.acmicpc.net/problem/28235


import sys

input = sys.stdin.readline


# [Summary] 코드마스터 2023

# 구호 SONGDO에 대해 HIGHSCHOOL로 응원.
# 구호 CODE에 대해 MASTER로 응원.
# 구호 2023에 대해 0611로 응원.
# 구호 ALGORITHM에 대해 CONTEST로 응원.


def main() -> None:

    # [Ideas]

    # 구호가 입력되면 응원을 출력하자.

    ##########

    data = input().rstrip()

    match data:
        case "SONGDO":
            print("HIGHSCHOOL")
        case "CODE":
            print("MASTER")
        case "2023":
            print("0611")
        case "ALGORITHM":
            print("CONTEST")

    ##########

    return


# [Review]

# 내일 오토마타 시험 잘보게 해주세요.
# 이왕이면 확률과 통계 시험도요.

# 근데 솔직히 준비 좀 열심히 해서 이번엔 잘 할 거 같긴 해요.


if __name__ == "__main__":
    main()
