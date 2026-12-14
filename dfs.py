def dfs(graph,start,goal,visited=None,path=None):
    if visited is None:
        visited=set()

    if path is None:
        path=[]

    visited.add(start)
    path.append(start)

    if start == goal:
        print(path)
        return True
    for n in graph[start]:
        if n not in visited:
            if dfs(graph,n,goal,visited, path):
                return True

    path.pop()
    return False

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D':[], 'E': [], 'F': [], 'G': []
}

dfs(graph,'A','G')