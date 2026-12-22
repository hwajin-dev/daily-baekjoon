import sys
input = sys.stdin.readline    # 입력을 빠르게 받기

n = int(input())                          # 사람 수
times = list(map(int, input().split()))   # 각자 돈을 뽑는 데 걸리는 시간

# 앞사람의 시간은 뒤에 선 모두가 같이 기다린다
# → 짧게 걸리는 사람부터 세우면 전체 합이 가장 작다 (그리디)
times.sort()                  # 오름차순 정렬

wait = 0                      # 지금 사람이 돈을 뽑을 때까지 걸린 시간
total = 0                     # 모든 사람의 wait를 더한 값 (답)
for t in times:               # 짧은 사람부터 한 명씩
    wait += t                 # 앞사람들 시간 + 내 시간 (누적 합)
    total += wait             # 이 사람이 걸린 시간을 답에 더하기

# 예) 1 2 3 3 4 → wait: 1 3 6 9 13 → total: 32
print(total)
