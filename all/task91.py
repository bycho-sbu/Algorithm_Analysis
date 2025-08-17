# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #9-1 |  Posted on 11/19 Due 11/25   |
# |:--|:--:|--:|
# 
# # Task #9-1
# 
# ## Edit Distance problem using recursive function
# 
# We have covered an Edit Distance problem in the class, in this programming practice, you need to practice what we have learned in the class. Most of the codes are available on the class slide, you may use the code from the slide. This week’s practice is to play with the dynamic programming then you can familiarize with the DP coding.
# 
# **Edit Distance problem using <ins>recursive function</ins>.**

# %% [markdown]
# #### Write your algorithm here:

# %%
def editDistance(str1, str2, m, n):
    """
    :type str1: string
    :type str2: string
    :type m: length of str1
    :type n: length of str2
    :rtype: integer
    """
    ### BEGIN SOLUTION
    # base 0 -> asdf insert all
    if m==0: 
        return n
    # base asdf -> 0 remove all 
    if n==0: 
        return m
    
    # take either one of the two
    if str1[m-1]==str2[n-1]: 
        return editDistance(str1,str2,m-1,n-1)
    return 1 + min(editDistance(str1, str2, m, n-1), #insert
                   editDistance(str1, str2, m-1, n), #remove
                    editDistance(str1, str2, m-1, n-1)) #replace
    ### END SOLUTION

# %%
X = "sunday"
Y = "saterday"
print(editDistance(X, Y, len(X), len(Y)))

# %% [markdown]
# #### Check the algorithm:

# %%
X = "abcdef"
Y = "azced"
assert editDistance(X, Y, len(X), len(Y)) == 3
X = "Tyrannosaurus"
Y = "Styracosaurus"
assert editDistance(X, Y, len(X), len(Y)) == 4
X = "Expelliarmus"
Y = "Riddikulus"
assert editDistance(X, Y, len(X), len(Y)) == 9
X = "labrador retriever"
Y = "gloden retriever"
assert editDistance(X, Y, len(X), len(Y)) == 7

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

X = "Last Kristmas"
Y = "White Christmas"
assert editDistance(X, Y, len(X), len(Y)) == 6

print("%s seconds" % (time.time() - start_time))


