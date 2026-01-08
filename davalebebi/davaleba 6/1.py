def has_path(graph, start, end, visited=None):
    if visited is None:
        visited = set()

    if start == end:
        return True

    visited.add(start)

    if start not in graph:
        return False

    for neighbor in graph[start]:
        if neighbor not in visited:
            if has_path(graph, neighbor, end, visited):
                return True

    return False


graph1 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

print("A -> E:", has_path(graph1, 'A', 'E'))  
print("C -> D:", has_path(graph1, 'C', 'D'))  
print("B -> D:", has_path(graph1, 'B', 'D'))  
print("E -> A:", has_path(graph1, 'E', 'A')) 

graph2 = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'],
    'E': ['F'],
    'F': ['H'],
    'G': [],
    'H': []
}

print("\nLarger graph tests:")
print("A -> H:", has_path(graph2, 'A', 'H'))
print("C -> G:", has_path(graph2, 'C', 'G'))
print("B -> H:", has_path(graph2, 'B', 'H')) 
print("D -> F:", has_path(graph2, 'D', 'F')) 
print("A -> G:", has_path(graph2, 'A', 'G')) 
