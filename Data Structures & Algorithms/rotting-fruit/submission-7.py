class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        fresh = 0
        
        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i, j, 0))
        min = 0
        while q:
            r, c, m = q.popleft()
            min = max(min, m)

            for dx, dy in directions:
                newR, newC = r + dx, c + dy

                if (0 <= newR < len(grid) and 0 <= newC < len(grid[0]) and grid[newR][newC]) == 1:
                    grid[newR][newC] = 2
                    fresh -= 1
                    q.append((newR, newC, min + 1))
        if fresh == 0:
            return min
        else:
            return -1