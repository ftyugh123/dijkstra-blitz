import os
from heapq import heappop, heappush

INF = 1 << 62


def shortest(n, graph):
    if n == 1:
        return 0
    target = n - 1
    dist = [INF] * n
    dist[0] = 0
    # Heap entries pack (distance, node) into one int: node < 8192.
    heap = [0]
    push, pop = heappush, heappop
    while heap:
        packed = pop(heap)
        d, u = packed >> 13, packed & 8191
        if d != dist[u]:
            continue
        if u == target:
            return d
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    idx = 1
    answers = []
    for _ in range(nums[0]):
        n, m = nums[idx], nums[idx + 1]
        idx += 2
        graph = [[] for _ in range(n)]
        for _ in range(m):
            u, v, w = nums[idx], nums[idx + 1], nums[idx + 2]
            idx += 3
            if u != v:
                graph[u].append((v, w))
        answers.append(str(shortest(n, graph)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
