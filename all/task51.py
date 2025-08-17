# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #5-1 |  Posted on 10/23 Due 10/30   |
# |:--|:--:|--:|
# 
# # Task #5-1
# 
# ## BFS Breadth-First-Search Implementation
# 
# Find all connected vertices from given a starting point.
# 
# ### Graph


import collections

def bfs(graph, start):
    # implement with queue
    queue = collections.deque()
    visited = []
    queue.append(start)
    visited.append(start)
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)
    return visited
    
    ### END SOLUTION


graph = {'A': set(['B', 'C']), \
         'B': set(['A', 'D', 'E']), \
         'C': set(['A', 'F']), \
         'D': set(['B']), \
         'E': set(['B', 'F']), \
         'F': set(['C', 'E'])}

print(bfs(graph, 'A'))
print(bfs(graph, 'F'))


def check_answer(answer, expected):
    i = 0
    depth = 0
    while i < len(answer):
        j = len(expected[depth])
        if set(answer[i:i+j]) != expected[depth]:
            return False
        i+=j
        depth+=1
    return True


print("your answer:", bfs(graph, 'A'))
expected=[{'A'}, {'B', 'C'}, {'D', 'E', 'F'}]
assert check_answer(bfs(graph, 'A'), expected)

print("your answer:", bfs(graph, 'B'))
expected=[{'B'}, {'A', 'D', 'E'}, {'C', 'F'}]
assert check_answer(bfs(graph, 'B'), expected)

print("your answer:", bfs(graph, 'C'))
expected=[{'C'}, {'A', 'F'}, {'B', 'E'}, {'D'}]
assert check_answer(bfs(graph, 'C'), expected)

print("your answer:", bfs(graph, 'D'))
expected=[{'D'}, {'B'}, {'A', 'E'}, {'C', 'F'}]
assert check_answer(bfs(graph, 'D'), expected)

print("your answer:", bfs(graph, 'E'))
expected=[{'E'}, {'B', 'F'}, {'A', 'C', 'D'}]
assert check_answer(bfs(graph, 'E'), expected)

print("your answer:", bfs(graph, 'F'))
expected=[{'F'}, {'C', 'E'}, {'A', 'B'}, {'D'}]
assert check_answer(bfs(graph, 'F'), expected)

# %% [markdown]
# #### Test your code with more cases:

# %%
test_graph = {'A': set(['B', 'C', 'E']), \
              'B': set(['A', 'E']), \
              'C': set(['A', 'D', 'E', 'F']), \
              'D': set(['C']), \
              'E': set(['A', 'B', 'C']), \
              'F': set(['C']), \
              'G': set(['H']), \
              'H': set(['G']), \
              'I': set(['K']), \
              'K': set(['I', 'J']), \
              'J': set(['K', 'L', 'M', 'N']), \
              'L': set(['J']), \
              'M': set(['J', 'N']), \
              'N': set(['J', 'M']) \
             }

# %%
print(bfs(test_graph, 'A'))
print(bfs(test_graph, 'C'))
print(bfs(test_graph, 'H'))
print(bfs(test_graph, 'K'))
print(bfs(test_graph, 'J'))
print(bfs(test_graph, 'M'))
print(bfs(test_graph, 'B'))
print(bfs(test_graph, 'L'))


# %%
expected = [{'A'}, {'B', 'C', 'E'}, {'D', 'F'}]
assert check_answer(bfs(test_graph, 'A'), expected)
expected = [{'C'}, {'A', 'D', 'E', 'F'}, {'B'}]
assert check_answer(bfs(test_graph, 'C'), expected)
expected = [{'H'}, {'G'}]
assert check_answer(bfs(test_graph, 'H'), expected)
expected = [{'K'}, {'I', 'J'}, {'L', 'M', 'N'}]
assert check_answer(bfs(test_graph, 'K'), expected)
expected = [{'J'}, {'K', 'L', 'M', 'N'}, {'I'}]
assert check_answer(bfs(test_graph, 'J'), expected)
expected = [{'M'}, {'J', 'N'}, {'K', 'L'}, {'I'}]
assert check_answer(bfs(test_graph, 'M'), expected)

# HIDDEN TESTSS
### BEGIN HIDDEN TESTS
expected = [{'B'}, {'A', 'E'}, {'C'}, {'D', 'F'}]
assert check_answer(bfs(test_graph, 'B'), expected)
expected = [{'L'}, {'J'}, {'K', 'M', 'N'}, {'I'}]
assert check_answer(bfs(test_graph, 'L'), expected)
### END HIDDEN TESTS

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

expected = [{'B'}, {'A', 'E'}, {'C'}, {'D', 'F'}]
assert check_answer(bfs(test_graph, 'B'), expected)

print("%s seconds" % (time.time() - start_time))

# %%



