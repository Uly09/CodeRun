import sys

n_top = 10
graph = [[0, 1, 0, 0, 0, 0, 0, 0, 0, 0], #1
[1, 0, 0, 1, 1, 0, 1, 0, 0, 0], #2
[0, 0, 0, 0, 1, 0, 0, 0, 1, 0], #3
[0, 1, 0, 0, 0, 0, 1, 0, 0, 0], #4
[0, 1, 1, 0, 0, 0, 0, 0, 0, 1], #5
[0, 0, 0, 0, 0, 0, 1, 0, 0, 1], #6
[0, 1, 0, 1, 0, 1, 0, 0, 0, 0], #7
[0, 0, 0, 0, 0, 0, 0, 0, 1, 0], #8
[0, 0, 1, 0, 0, 0, 0, 1, 0, 0], #9
[0, 0, 0, 0, 1, 1, 0, 0, 0, 0]] #10
start_top, end_top = 5, 4

def search(forward: int, target: int, visited: set[int], path: list[int], lengths: list[int]):
    if graph[forward][target] == 1:
        lengths.append(len(path))
        return

    for next in range(n_top):
        if graph[forward][next] == 1 and next not in visited:
            if lengths and (len(path) + 1) > min(lengths):
                continue

            visited.add(next)
            path.append(next)
            search(next, target, visited, path, lengths)
            path.pop()
            visited.remove(next)

if start_top == end_top:
    print(0)
else:
    lengths = []
    search(start_top - 1, end_top - 1, {start_top - 1}, [start_top - 1], lengths)
    if not lengths:
        print(-1)
    else:
        print(min(lengths))