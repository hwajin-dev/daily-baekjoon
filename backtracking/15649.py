import sys
input = sys.stdin.readline

N, M = map(int, input().split())
seq = []
visited = [False] * (N + 1)

def backtrack():
    if len(seq) == M:          # 1) 다 골랐으면 출력하고 끝
        print(*seq)
        return
    for i in range(1, N + 1):  # 2) 다음 자리에 올 수 있는 후보 1~N
        if not visited[i]:     #    아직 안 쓴 수만
            visited[i] = True
            seq.append(i)
            backtrack()        #    한 칸 더 깊이
            seq.pop()          # 3) 돌아오면 되돌리기
            visited[i] = False

backtrack()
