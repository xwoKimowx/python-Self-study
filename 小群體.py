while True:
    try:
        N = int(input())
        friends = list(map(int, input().split()))
    except:
        break
    group = 0
    for i in range(N):
        if friends[i] != -1:
            now = i
            next = friends [now]
            while next != i:
                next = friends [now]
                friends [now] = -1
                now = next
            group = group + 1
    print(group)