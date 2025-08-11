K, M = map(int, input().split())

lists = []
for _ in range(K):
    data = list(map(int, input().split()))
    lists.append(data[1:]) 

max_value = 0

def dfs(index, current_sum):
    global max_value
    if index == K:
        max_value = max(max_value, current_sum % M)
        return
    for num in lists[index]:
        dfs(index + 1, current_sum + num*num)

dfs(0, 0)
print(max_value)