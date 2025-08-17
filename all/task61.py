# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #6-1 |  Posted on 10/31 Due 11/6   |
# |:--|:--:|--:|
# 
# # Task #6-1
# 
# ## PRIM's minimum spanning tree implementation
# 
# #### Guide:
# Weight in matrix format 

# %%
Weight = [ [0,  4,  0,  0,  0,  0,   0,  8,  0],
      [4,  0,  8,  0,  0,  0,   0, 11,  0],
      [0,  8,  0,  7,  0,  4,   0,  0,  2],
      [0,  0,  7,  0,  9, 14,   0,  0,  0],
      [0,  0,  0,  9,  0, 10,   0,  0,  0],
      [0,  0,  4, 14, 10,  0,   2,  0,  0],
      [0,  0,  0,  0,  0,  2,   0,  1,  6],
      [8, 11,  0,  0,  0,  0,   1,  0,  7],
      [0,  0,  2,  0,  0,  0,   6,  7,  0]]

V = [ 0, 1, 2, 3, 4, 5, 6, 7, 8]

# %% [markdown]
# #### Write your algorithm here:

# %%
def prim(Vertex, Weight, Starting_Vertex):
	# for each vertex
	# explore its neighbor to find the min edges
	# update the weight
	
	mst = [None] * len(Vertex)
	inMst = [False] * len(Vertex)
	minWeight = [float('inf')] * len(Vertex)
	minWeight[Starting_Vertex] = 0
	
	for _ in range(len(Vertex)):
		minedge = float('inf')
		i = -1
		for j in range(len(Vertex)):
			if not inMst[j] and minWeight[j] < minedge:
				minedge = minWeight[j]
				i =j
		inMst[i] = True
		
		for k in range(len(Vertex)):
			weight = Weight[i][k]
			if weight > 0 and not inMst[k] and weight < minWeight[k]:
				minWeight[k] = weight
				mst[k] = i
	return mst


# %%
print(prim(V, Weight, 0))

# %% [markdown]
# #### Check the algorithm:

# %%
def check_algo(Vertex, Weight):
    for i in range(len(Vertex)):
        P = prim(Vertex, Weight, i)
        assert len(P) == len(Vertex), "The length of the result is not correct. (Starting point: %r)" %i
        assert P[i] == None, "The result list at starting point is not 'None' (Starting point: %r)" %i
        s = 0
        set_list = [set()]
        for j in range(len(Vertex)):
            if P[j] == None: continue
            w = Weight[j][P[j]]
            assert w > 0, "Vertex %r and %r are not linked. (Starting point: %r)" %(j, P[j], i)
            flag = False
            for sl in set_list:
                if {j, P[j]} in sl: 
                    assert False, "The result is Cyclic graph. (Starting point: %r)" %i
                if j in sl or P[j] in sl:
                    flag = True
                    sl.add(j)
                    sl.add(P[j])
                    break
            if not flag:
                set_list.append({j, P[j]})
            s += w
        assert s == 37, "The result is not minimum. (Starting point: %r)" %i
    return

check_algo(V, Weight)

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

check_algo(V, Weight)

print("%s seconds" % (time.time() - start_time))

# %%



