# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #5-1 |  Posted on 10/23 Due 10/30   |
# |:--|:--:|--:|
# 
# # Task #5-2
# 
# ## BFS Breadth-First-Search Implementation
# 
# List all possible paths between a start and goal vertex.
# 
# ### Graph
# 
# ![graph](./task5-1_graphic.png)

# %%
graph = {'A': set(['B', 'C']), \
         'B': set(['A', 'D', 'E']), \
         'C': set(['A', 'F']), \
         'D': set(['B']), \
         'E': set(['B', 'F']), \
         'F': set(['C', 'E'])}

# %% [markdown]
# <br><br><br><br>
# ### Tip) *generators* and *yield*
# 
# Generator functions allow you to declare a function that behaves like an iterator, i.e. it can be used in a for loop.<br>
# The generator function is defined like a normal function, but whenever it needs to generate a value, it does so with the *yield* keyword rather than *return*. If the body of a def contains *yield*, the function automatically becomes a generator function.<br>
# [More information](https://wiki.python.org/moin/Generators)

# %%
# Normal list operation
def double(L):
    return [x*2 for x in L]

print('Normal list operation: ', double([1, 2, 3, 4, 5]))

# explicitly write a generator function
def double(L):
    for x in L:
        yield x*2
        
print('Generator function: ', list(double([1, 2, 3, 4, 5])))

# %%
# Build and return a list
def firstn(n):
    num, nums = 0, []
    while num < n:
        nums.append(num)
        num += 1
    return nums

print(sum(firstn(5)))

# a generator that yields items instead of returning a list
def firstn(n):
    num = 0
    while num < n:
        yield num
        num += 1

print(sum(firstn(5)))

# %%
def example1():
    yield 1
    yield 2
    yield 3

def example2(num):
    for i in range(1, num+1):
        if i % 2 == 0:
            yield i
            
print('list(example1()):', list(example1()))
print('list(example2()):', list(example2(10)))

# %% [markdown]
# <br><br><br><br>
# #### Write your algorithm here:

# %%
import collections

def bfs_paths(graph, start, goal):
    """
    :type graph: given as above
    :type start: vertex, ie) 'A'
    :type goal: vertex, ie) 'F'
    :rtype: all paths between start and goal vertex, 
            ie) [['A', 'C', 'F'], ['A', 'B', 'E', 'F']]
    """
        
    ### BEGIN SOLUTION
    # listing all possible pairs using yield
    queue = collections.deque([[start]])
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            yield path
        
        for neighbor in graph[node]:
            if neighbor not in path:
                new_path = path + [neighbor]
                queue.append(new_path)
        
        
   

# %% [markdown]
# #### Test the algorithm:

# %%
print(list(bfs_paths(graph, 'A', 'F')))

# %% [markdown]
# #### Check the algorithm:

# %%
def check_answer(ans, exp):
    for a in iter(ans):
        if a not in exp:
            return False
    return True

# %%
print("Your answer:", list(bfs_paths(graph, 'A', 'F')))
expected = [['A', 'C', 'F'], ['A', 'B', 'E', 'F']]
assert check_answer(bfs_paths(graph, 'A', 'F'), expected)

print("Your answer:", list(bfs_paths(graph, 'C', 'D')))
expected = [['C', 'A', 'B', 'D'], ['C', 'F', 'E', 'B', 'D']]
assert check_answer(bfs_paths(graph, 'C', 'D'), expected)

print("Your answer:", list(bfs_paths(graph, 'B', 'D')))
expected = [['B', 'D']]
assert check_answer(bfs_paths(graph, 'B', 'D'), expected)

# %% [markdown]
# #### Test your code with more cases:
# 
# ![test_graph](./task5-1_testgraph.png)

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
              'N': set(['J', 'M'])\
             }

# %%
print(list(bfs_paths(test_graph, 'A', 'F')))

# %%
expected = [['A', 'C', 'F'], ['A', 'E', 'C', 'F'], ['A', 'B', 'E', 'C', 'F']]
assert check_answer(bfs_paths(test_graph, 'A', 'F'), expected)
expected = [['C', 'A', 'B'], ['C', 'E', 'B'], ['C', 'A', 'E', 'B'], ['C', 'E', 'A', 'B']]
assert check_answer(bfs_paths(test_graph, 'C', 'B'), expected)
expected = [['H', 'G']]
assert check_answer(bfs_paths(test_graph, 'H', 'G'), expected)
expected = [['K', 'J', 'L']]
assert check_answer(bfs_paths(test_graph, 'K', 'L'), expected)
expected = [['J', 'K', 'I']]
assert check_answer(bfs_paths(test_graph, 'J', 'I'), expected)
expected = [['M', 'J', 'K'], ['M', 'N', 'J', 'K']]
assert check_answer(bfs_paths(test_graph, 'M', 'K'), expected)
expected = []
assert check_answer(bfs_paths(test_graph, 'A', 'G'), expected)

# HIDDEN TESTSS
### BEGIN HIDDEN TESTS
### END HIDDEN TESTS

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

for i in ['A', 'B', 'C', 'D', 'E', 'F']:
    for j in ['A', 'B', 'C', 'D', 'E', 'F']:
        if not i == j:
            p = bfs_paths(graph, i, j)
            
for i in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N']:
    for j in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N']:
        if not i == j:
            p = bfs_paths(test_graph, i, j)
print("%s seconds" % (time.time() - start_time))


