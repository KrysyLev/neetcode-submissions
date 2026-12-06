class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0 

        visit = set()
        rows, cols = len(grid), len(grid[0])
        result = 0

        def bfs(r, c):
            q = deque()
            visit.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.popleft()
                directions = [
                    [1, 0],
                    [-1, 0],
                    [0, 1],
                    [0, -1],
                ]

                for direction_row, direction_col in directions:
                    r, c = row + direction_row, col + direction_col
                    if (r in range(rows) and
                        c in range(cols) and
                        grid[r][c] == "1" and
                        (r, c) not in visit):

                        visit.add((r, c))
                        q.append((r, c))
                        


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visit:
                    bfs(r, c)
                    result += 1
        
        return result
