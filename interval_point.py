n = int(input())
arr = []
for _ in range(n):
    ai,bi = map(int,input().split())
    arr.append((ai,bi))
arr.sort(key=lambda x : x[1])

count = 0
last = -float('inf')

for ai,bi in arr:
    if ai > last:
        count += 1
        last = bi

print(count)
