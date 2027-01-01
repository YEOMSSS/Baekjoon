# Authored by : marigold2003
# Date : 2027-01-01
# Link : https://www.acmicpc.net/problem/2468


import sys

input = sys.stdin.readline


# [Summary] 안전 영역

# 어떤 지역의 높이 정보가 주어졌을 때,
# 장마철에 물에 잠기지 않는 안전한 영역의 최대 개수를 계산하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 딱봐도 격자그래프. 섬찾기네. bfs 쓸래.
    # 그래도 그래프는 좀 재활 됐는데 바로 쓸 수 있겠지?

    # 근데 약간 꼬운게 비가 얼마나 오는지를 안줬네.
    # 이거는 다 돌려봐야 된다. 이거 실버 1이라고?

    ##########

    from collections import deque

    N = int(input())
    board = [list(map(int, input().split())) for _ in range(N)]

    dir = ((-1, 0), (0, 1), (1, 0), (0, -1))

    def bfs(y, x, rain):
        queue = deque()

        queue.append((y, x))
        visited[y][x] = True

        while queue:
            r, c = queue.popleft()

            for dr, dc in dir:
                nr, nc = r + dr, c + dc

                if nr < 0 or nc < 0:
                    continue
                if N <= nr or N <= nc:
                    continue
                if visited[nr][nc]:
                    continue

                if board[nr][nc] <= rain:
                    continue

                visited[nr][nc] = True
                queue.append((nr, nc))

    result = 0

    for rain in range(0, 101):
        count = 0
        visited = [[False] * N for _ in range(N)]

        for r in range(N):
            for c in range(N):
                if visited[r][c]:
                    continue
                if board[r][c] <= rain:
                    continue
                bfs(r, c, rain)
                count += 1

        if not count:
            break
        result = max(result, count)

    print(result)

    ##########

    return


# [Review]

# 섬 찾기 같은 느낌인데.
# 섬을 구분할필요는 딱히 없긴하다만.
# 비가 점점 많이 내리게 하는 게 포인트.
# 다 잠기면 셀 필요가 없다.


if __name__ == "__main__":
    main()
