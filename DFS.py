graph={
    '5':['3','4'],
    '3':['6','7'],
    '4':['9','8'],
    '6':[],
    '7':[],
    '9':[],
    '8':[]
}
visited=set()
def dfs(visited,graph,node):
    if node not in visited:
        print(node)
        visited.add(node)
        for neighbour in graph[node]:
            dfs(visited,graph,neighbour)
print("Depth first search")
dfs(visited,graph,'5')