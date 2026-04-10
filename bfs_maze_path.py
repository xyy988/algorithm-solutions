from collections import deque
n,m = map(int,input().split())
grid = [[0]*(m+1)]
dire = [(1,0),(0,1)]
for _ in range(n):
    row = [0]+list(map(int,input().split()))
    grid.append((row))
def bfs(grid):
    ans = 0
    q = deque()
    q.append((1,1))
    if grid[1][1] == 1:
        return 0
    else :
        while q:
            x,y = q.popleft()
            if x==n and y==m:
                ans += 1
                continue
            for dx,dy in dire:
                nx = dx+x
                ny = dy+y
                if 1<=nx<=n and 1<=ny<=m and grid[nx][ny] == 0:
                    q.append((nx,ny))
    return ans
res = bfs(grid)
print(res)
