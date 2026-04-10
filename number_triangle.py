n = int(input())
arr = []
for _ in range(n):
    row = list(map(int,input().split()))
    arr.append((row))

dp = arr[-1][:]

for i in range(n-2,-1,-1):
    for j in range(i+1):
        dp[j] = arr[i][j] + max(dp[j],dp[j+1])

print(dp[0])
