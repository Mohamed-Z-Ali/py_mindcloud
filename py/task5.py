import re

N, M = map(int, input().split())

matrix = [input() for _ in range(N)]

decoded = ''
for col in range(M):
    for row in range(N):
        decoded += matrix[row][col]

decoded = re.sub(r'(?<=\w)[^a-zA-Z0-9]+(?=\w)', ' ', decoded)

print(decoded)