class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                elif grid[i][j] == 1:
                    fresh += 1
        
        minutes = 0
        while q:
            x, y, d = q.popleft()
            minutes = max(minutes, d)
            for dx, dy in [(1,0), (0, 1), (-1, 0), (0, -1)]:
                newX, newY = x + dx, y + dy
                if (0 <= newX < len(grid) and 0 <= newY < len(grid[0]) and grid[newX][newY] == 1):
                    grid[newX][newY] = 2
                    fresh -= 1
                    q.append((newX, newY, d + 1))

        return minutes if fresh == 0 else -1