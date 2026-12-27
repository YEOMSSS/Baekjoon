# Authored by : marigold2003
# Date : 2026-12-05
# Link : https://www.acmicpc.net/problem/25501


import sys

input = sys.stdin.readline


# [Summary] 재귀의 귀재

# 재귀를 이용해 팰린드롬을 굴릴 수 있다.

# #include <stdio.h>
# #include <string.h>

# int recursion(const char *s, int l, int r){
#     if(l >= r) return 1;
#     else if(s[l] != s[r]) return 0;
#     else return recursion(s, l+1, r-1);
# }

# int isPalindrome(const char *s){
#     return recursion(s, 0, strlen(s)-1);
# }

# int main(){
#     printf("ABBA: %d\n", isPalindrome("ABBA")); // 1
#     printf("ABC: %d\n", isPalindrome("ABC"));   // 0
# }

# 위 코드대로 구현하여
# 재귀 횟수와 그 결과를 출력하시오.


def main() -> None:

    # [Ideas]

    # 주어진 대로 파이썬으로 짜보자.

    ##########

    def recursion(string, left, right):
        nonlocal cnt
        cnt += 1

        if left >= right:
            return 1
        elif string[left] != string[right]:
            return 0
        else:
            return recursion(string, left + 1, right - 1)

    def isPalindrome(string):
        return recursion(string, 0, len(string) - 1)

    T = int(input())
    for _ in range(T):
        string = input().rstrip()
        cnt = 0
        print(isPalindrome(string), cnt)

    ##########

    return


# [Review]

# cnt를 가라쳤다.
# 당연히 재귀함수 안에서 세주는게 좋음.


if __name__ == "__main__":
    main()
