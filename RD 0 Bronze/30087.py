# Authored by : marigold2003
# Date : 2026-12-02
# Link : https://www.acmicpc.net/problem/30087


import sys

input = sys.stdin.readline


# [Summary] 진흥원 세미나

# Algorithm	                204
# DataAnalysis	            207
# ArtificialIntelligence	302
# CyberSecurity	            B101
# Network	                303
# Startup	                501
# TestStrategy	            105

# 세미나가 입력되면 어느 교실에서 열리는지 출력하시오.


def main() -> None:

    # [Ideas]

    # 딕셔너리에 저장할까...
    # 사실 분기로도 충분하지만.

    ##########

    sdict = {
        "Algorithm": "204",
        "DataAnalysis": "207",
        "ArtificialIntelligence": "302",
        "CyberSecurity": "B101",
        "Network": "303",
        "Startup": "501",
        "TestStrategy": "105",
    }

    N = int(input())
    for _ in range(N):
        s = input().rstrip()
        print(sdict[s])

    ##########

    return


# [Review]

# 구현 방법은 여러가지.


if __name__ == "__main__":
    main()
