import sys
input = sys.stdin.readline

n, k = map(int, input().split())
coins = [int(input()) for _ in range(n)]

count = 0
for coin in reversed(coins):   # 큰 동전부터
    count += k // coin         # 이 동전을 몇 개 쓰는지
    k %= coin                  # 남은 금액
print(count)