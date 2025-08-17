# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #6-2 |  Posted on 10/31 Due 11/6   |
# |:--|:--:|--:|
# 
# # Task #6-2
# 
# ## Kruskal’s minimum spanning tree Implementation
# 
# #### Guide:
# Graph is given as following format

# %%
graph = {'vertices': ['A', 'B', 'C', 'D'],
        'edges': set([
            ('A', 'B', 1),
            ('A', 'C', 5),
            ('A', 'D', 3),
            ('B', 'C', 4),
            ('B', 'D', 2),
            ('C', 'D', 1),
            ])}

# %% [markdown]
# #### Write your algorithm here:

# %%
### BEGIN SOLUTION

def kruskal( nodes, edges ):
    """
    :type graph: given as above
    :rtype: all connected forest or a tree 
            ie) [('A', 'B', 1), ('C', 'D', 1), ('B', 'D', 2)]
    """
    # sort by smallest 
    # each node as its own component
    mst = []
    sortlist = sorted(edges, key=lambda edge: edge[2])
    components = {v: v for v in nodes}

    def find(vertex):
        while components[vertex] != vertex:
            vertex = components[vertex]
        return vertex
    
    def union(u,v):
        rootu = find(u)
        rootv = find(v)

        if rootu != rootv:
            components[rootu] = rootv
        
    for u,v,w in sortlist:
        if find(u) != find(v):
            mst.append((u,v,w))
            union(u,v)
    return mst
   
### END SOLUTION


# %%
print(kruskal(graph['vertices'], graph['edges']))

# %% [markdown]
# #### Check the algorithm:

# %%
assert set(kruskal(graph['vertices'], graph['edges'])) == {('C', 'D', 1), ('A', 'B', 1), ('B', 'D', 2)}

nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
edges = [ ("A", "B", 7), ("A", "D", 5),
         ("B", "C", 8), ("B", "D", 9), ("B", "E", 7),
         ("C", "E", 5),
         ("D", "E", 15), ("D", "F", 6),
         ("E", "F", 8), ("E", "G", 9),
         ("F", "G", 11)]

#assert set(kruskal(nodes, edges)) == {('A', 'D', 5), ('B', 'E', 7), ('D', 'F', 6), ('C', 'E', 5), ('B', 'C', 8), ('A', 'B', 7)}
assert set(kruskal(nodes, edges)) == {('A', 'D', 5), ('B', 'E', 7), ('D', 'F', 6), ('C', 'E', 5), ('A', 'B', 7),('E','G',9)}

nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
edges = [ ("A", "B", 4), ("A", "H", 8),
         ("B", "C", 8), ("B", "H", 11),
         ("C", "D", 7), ("C", "F", 4), ("C", "I", 2),
         ("D", "E", 9), ("D", "F", 14),
         ("E", "F", 10),
         ("F", "G", 2), 
         ("G", "H", 1), ("G", "I", 6), 
         ("H", "I", 7)]

k = kruskal(nodes, edges)
#assert set(k) == {('G', 'H', 1), ('C', 'I', 2), ('F', 'G', 2), ('A', 'B', 4), ('C', 'F', 4), ('G', 'I', 6), ('C', 'D', 7), ('H', 'I', 7)}
assert set(k) == {('G', 'H', 1), ('C', 'I', 2), ('F', 'G', 2), ('A', 'B', 4), ('C', 'F', 4), ('C', 'D', 7), ('A', 'H', 8),('D','E',9)}

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

assert set(kruskal(graph['vertices'], graph['edges'])) == {('C', 'D', 1), ('A', 'B', 1), ('B', 'D', 2)}

nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
edges = [ ("A", "B", 7), ("A", "D", 5),
         ("B", "C", 8), ("B", "D", 9), ("B", "E", 7),
         ("C", "E", 5),
         ("D", "E", 15), ("D", "F", 6),
         ("E", "F", 8), ("E", "G", 9),
         ("F", "G", 11)]

assert set(kruskal(nodes, edges)) == {('A', 'D', 5), ('C', 'E', 5), ('D', 'F', 6), ('A', 'B', 7), ('B', 'E', 7), ('E', 'G', 9)}

nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
edges = [ ("A", "B", 4), ("A", "H", 8),
         ("B", "C", 8), ("B", "H", 11),
         ("C", "D", 7), ("C", "F", 4), ("C", "I", 2),
         ("D", "E", 9), ("D", "F", 14),
         ("E", "F", 10),
         ("F", "G", 2),
         ("G", "H", 1), ("G", "I", 6),
         ("H", "I", 7)]

k = kruskal(nodes, edges)

assert set(k) == {('G', 'H', 1), ('C', 'I', 2), ('F', 'G', 2), ('A', 'B', 4), ('C', 'F', 4), ('C', 'D', 7), ('A', 'H', 8), ('D', 'E', 9)}

print("%s seconds" % (time.time() - start_time))

# %%



