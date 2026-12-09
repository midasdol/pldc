def check(d):
    if d%2 ==0:
        return False
    return True
n = int(input())
for _ in range(n):
    d= int(input())
    a = list(map(int,input().split()))
    c = set(a)
    for i in c:
        tong = a.count(i)
        if tong %2 != 0:
            print(i)