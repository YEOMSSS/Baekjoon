# Authored by : marigold2003
# Date : 2027-01-01
# Link : https://www.acmicpc.net/problem/4948


import sys

input = sys.stdin.readline


# [Summary] 베르트랑 공준

# 자연수 n이 주어졌을 때, n보다 크고, 2n보다 작거나 같은
# 소수의 개수를 구하는 프로그램을 작성하시오.

# 1 ≤ n ≤ 123,456


def main() -> None:

    # [Ideas]

    # 이거는 체지, 그렇지?

    ##########

    def sieve(n):
        # 입력: n (정수)
        # 상태: 0 ~ n까지 소수 여부 배열
        is_prime = [True] * (n + 1)

        # 조건: 0, 1은 소수가 아님 (불변량 정리)
        if n >= 0:
            is_prime[0] = False
        if n >= 1:
            is_prime[1] = False

        # 연산: i <= sqrt(n) 까지만 배수 제거
        for i in range(2, int(n**0.5) + 1):
            if is_prime[i]:  # 아직 제거되지 않았다면
                # 상태 변화: i의 배수 제거
                for multiple in range(i * i, n + 1, i):
                    is_prime[multiple] = False

        # 결과 확인: True인 인덱스만 반환
        return is_prime

    is_prime = sieve(300000)
    while True:
        N = int(input())
        if N == 0:
            return
        print(sum(is_prime[N + 1 : 2 * N + 1]))

    ##########

    return


# [Review]

# 예전에 만들어둔 에라토스테?네스의 체를 이용하자.


if __name__ == "__main__":
    main()
