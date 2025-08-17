# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #9-2 |  Posted on 11/19 Due 11/25   |
# |:--|:--:|--:|
# 
# # Task #9-2
# 
# ## Edit Distance problem using dynamic programming
# 
# We have covered an Edit Distance problem in the class, in this programming practice, you need to practice what we have learned in the class. Most of the codes are available on the class slide, you may use the code from the slide. This week’s practice is to play with the dynamic programming then you can familiarize with the DP coding.
# 
# **Edit Distance problem using <ins>Dynamic Programming</ins>.**

# %% [markdown]
# #### Write your algorithm here:

# %%
def editDistDP(str1, str2, m, n):
    """
    :type str1: string
    :type str2: string
    :type m: length of str1
    :type n: length of str2
    :rtype: integer
    """
    ### BEGIN SOLUTION
    dp = [[0 for x in range(n+1)] for x in range(m+1)] 
    # Fill d[][] in bottom up manner
    for i in range(m+1): 
        for j in range(n+1): 
            if i == 0: 
                dp[i][j] = j 
            elif j == 0: 
                dp[i][j] = i
            elif str1[i-1] == str2[j-1]: 
                dp[i][j] = dp[i-1][j-1] #insert     remove    replace
            else: dp[i][j] = 1 + min(dp[i][j-1], dp[i-1][j], dp[i-1][j-1]) 
    return dp[m][n]
    ### END SOLUTION

# %%
X = "XMJYAUZYYZFG"
Y = "MZJAWXUXADRY"
print(editDistDP(X, Y, len(X), len(Y)))

# %% [markdown]
# #### Check the algorithm:

# %%
X = "abcdef"
Y = "azced"
assert editDistDP(X, Y, len(X), len(Y)) == 3
X = "Tyrannosaurus"
Y = "Styracosaurus"
assert editDistDP(X, Y, len(X), len(Y)) == 4
X = "Expelliarmus"
Y = "Riddikulus"
assert editDistDP(X, Y, len(X), len(Y)) == 9
X = "labrador retriever"
Y = "gloden retriever"
assert editDistDP(X, Y, len(X), len(Y)) == 7
X = "Pneumonoultramicroscopicsilicovolcanoconiosis"
Y = "Pseudopseudohypoparathyroidism"
assert editDistDP(X, Y, len(X), len(Y)) == 35

# %% [markdown]
# #### Check the execution time:
# 
# Compare it with the result of Task17

# %%
import time

start_time = time.time()

X = "Last Kristmas"
Y = "White Christmas"
assert editDistDP(X, Y, len(X), len(Y)) == 6

print("%s seconds" % (time.time() - start_time))


