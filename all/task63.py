# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #6-3 |  Posted on 10/31 Due 11/6   |
# |:--|:--:|--:|
# 
# 
# # Task #6-3
# 
# ##   Cheapest Flights Within K Stops <br>
# 
# 
# ### Description:
# There are n cities connected by m flights. Each flight starts from city u and arrives at v with a price w.
# 
# Now given all the cities and flights, together with starting city src and the destination dst, your task is to find the cheapest price from src to dst with up to k stops. If there is no such route, output -1.
# 
# <br><br>
# 
# ## Example 1:
# #### Input:
# n = 3, edges = [[0,1,100],[1,2,100],[0,2,500]]
# src = 0, dst = 2, k = 1
# #### Output: 
# 200
# #### Explanation: 
# The graph looks like this:
# 
# 
# 
# ![image.png](attachment:image.png)
# The cheapest price from city 0 to city 2 with at most 1 stop costs 200, as marked red in the picture
# 
# <br><br>
# 
# 
# 
# 
# 
# ## Example 2:
# #### Input: 
# n = 3, edges = [[0,1,100],[1,2,100],[0,2,500]]
# src = 0, dst = 2, k = 0
# #### Output:
# 500
# #### Explanation: 
# The graph looks like this:
# 
# ![image.png](attachment:image.png)
# The cheapest price from city 0 to city 2 with at most 0 stop costs 500, as marked blue in the picture.
# 
# 
# <br><br>
# ### Constraints:
# 
# -The number of nodes n will be in range [1, 100], with nodes labeled from 0 to n - 1. <br>
# -The size of flights will be in range [0, n * (n - 1) / 2]. <br>
# -The format of each flight will be (src, dst, price). <br>
# -The price of each flight will be in the range [1, 10000]. <br>
# -k is in the range of [0, n - 1]. <br>
# -There will not be any duplicated flights or self cycles.

# %%


# %%


# %%
import time

# %%
def findCheapestPrice(n, flights, src, dst, k):
	distance = [float('inf')] * n
	distance[src] = 0
	
	for _ in range(k+1):
		tempdistance = distance[:]
		for u,v,price in flights:
			if distance[u] != float('inf') and distance[u] + price < tempdistance[v]:
				tempdistance[v] = distance[u] + price
		distance = tempdistance
	return distance[dst] if distance[dst] != float('inf') else -1


# %% [markdown]
# #### Test your code freely:

# %%
start_time = time.time()

print(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,2,1)) #Prints 200
print(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,2,0)) #Prints 500
print(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,0,0)) #Prints 0
 
print(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,1)) #Prints 800
print(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,2)) #Prints 500
print(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,5)) #Prints 400 
print(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],4,1,5)) #Prints -1

print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],0,1,5)) #Prints 150
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],0,1,0)) #Prints 500
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],4,3,0)) #Prints -1
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],4,3,1)) #Prints 150
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],3,2,5)) #Prints 250

print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],0,2,1)) #Prints 600
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],0,2,5)) #Prints 160
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],2,1,5)) #Prints 150
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],3,1,5)) #Prints 50
print(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],2,4,5)) #Prints 120
print("%s seconds" % (time.time() - start_time))



# %%

assert(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,2,1)==200)  
assert(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,2,0)==500)  
assert(findCheapestPrice(3, [[0,1,100],[1,2,100],[0,2,500]],0,0,0)==0)  
 
assert(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,1)==800)  
assert(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,2)==500)  
assert(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],0,4,5)==400)   
assert(findCheapestPrice(5, [[0,1,100],[1,2,100],[1,3,300],[2,3,100],[3,4,100],[0,4,800]],4,1,5)==-1) 

assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],0,1,5)==150)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],0,1,0)==500)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],4,3,0)==-1)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],4,3,1)==150)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,100],[4,1,50]],3,2,5)==250)  

assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],0,2,1)==600)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],0,2,5)==160)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],2,1,5)==150) 
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],3,1,5)==50)  
assert(findCheapestPrice(5, [[0,1,500],[1,2,100],[1,3,100],[2,3,100],[3,4,100],[0,4,10],[4,1,50],[3,2,50],[3,1,50],[3,0,10]],2,4,5)==120)  



