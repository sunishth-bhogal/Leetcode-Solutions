class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0 
        seen = set()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r,c) not in seen:
                    count += 1
                    seen.add((r,c))
                    queue = deque([(r, c)]) 
                
                    while queue:
                        row, col = queue.popleft()
                        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            nr = row + dr
                            nc = col + dc
                            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == "1" and (nr, nc) not in seen:
                                seen.add((nr,nc))
                                queue.append((nr,nc))
        
        return count
    

        

