# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #9-3 |  Posted on 11/19 Due 11/25   |
# |:--|:--:|--:|
# 
# 
# # Task #9-3
# 
# ## Distance Between Bus Stops
# 
# A bus has n stops numbered from 0 to n - 1 that form a circle. We know the distance between all pairs of neighboring stops where distance[i] is the distance between the stops number i and (i + 1) % n. <br>
# 
# The bus goes along both directions i.e. clockwise and counterclockwise. <br>
# Return the shortest distance between the given start and destination stops. <br> <br>
# Ex. 1 <br>
# ![image.png](attachment:image.png)
# 
# Input: distance = [1,2,3,4], start = 0, destination = 1 <br>
# Output: 1 <br>
# Explanation: Distance between 0 and 1 is 1 or 9, minimum is 1. <br> <br>
# 
# Ex. 2 <br>
# ![image-2.png](attachment:image-2.png)
# Input: distance = [1,2,3,4], start = 0, destination = 2 <br>
# Output: 3 <br>
# Explanation: Distance between 0 and 2 is 3 or 7, minimum is 3. <br><br>
# 
# Ex. 3 <br>
# ![image-3.png](attachment:image-3.png)
# Input: distance = [1,2,3,4], start = 0, destination = 3 <br>
# Output: 4 <br>
# Explanation: Distance between 0 and 3 is 6 or 4, minimum is 4. <br><br>
# 
# ### Constraints:
# 1 <= n <= 10^4 <br>
# distance.length == n <br>
# 0 <= start, destination < n <br>
# 0 <= distance[i] <= 10^4 <br>

# %% [markdown]
# #### Write your algorithm here:

# %%
from typing import List

def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
    #CODE HERE
    
    clockwise = sum(distance[start:destination])
    total_distance = sum(distance)
    counterclockwise = total_distance - clockwise
    return min(clockwise, counterclockwise)

# %% [markdown]
# #### Run your code:

# %%
print(distanceBetweenBusStops(0,[1,2,3,4],0,2))
print(distanceBetweenBusStops(0,[1,2,3,4],0,1))
print(distanceBetweenBusStops(0,[1,2,3,4,5,6,7],0,1))
print(distanceBetweenBusStops(0,[1,2,3,4,5,6,7],0,4))

# %% [markdown]
# #### Check the algorithm with test cases

# %%
import time

start_time = time.time()

print()
assert(distanceBetweenBusStops(0,[1,2,3,4],0,2)==3)
assert(distanceBetweenBusStops(0,[1,2,3,4],0,1)==1)
assert(distanceBetweenBusStops(0,[1,2,3,4,5,6,7],0,1)==1)
assert(distanceBetweenBusStops(0,[1,2,3,4,5,6,7],0,4)==10)

print("%s seconds" % (time.time() - start_time))

# %%



