n = int(input())
students = []
for _ in range(n):
    name,score = input().split()
    score = int(score)
    students.append((name,score))
students.sort(key=lambda x :(-x[1],x[0]))
for name,score in students:
    print(f"{name} {score}")
