# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #8-1 |  Posted on 11/06 Due 11/13   |
# |:--|:--:|--:|
# 
# # Task #8-1
# 
# ## Binomial Coefficients problem
# 
# We have covered Binomial Coefficients problem in the class, in this programming practice, you need to practice what we have learned in the class. Most of the codes are available on the class slide, you may use the code from the slide. This week’s practice is to play with the dynamic programming then you can familiarize with the DP coding.
# 
# Solve Binomial Coefficients problem using _recursive function_.

# %% [markdown]
# #### Write your algorithm here:

# %%
def binomialCoeff_recursive(n, k):
    """
    :type n: integer
    :type k: integer
    :rtype: integer
    """
    ### BEGIN SOLUTION
    # nC0 = 1 or nCn = 1
    if(k ==0 or k == n):
        return 1
    return binomialCoeff_recursive(n-1, k-1) + binomialCoeff_recursive(n-1,k)
    ### END SOLUTION

# %%
n = 5
k = 2
print(binomialCoeff_recursive(n , k))

# %% [markdown]
# #### Check the algorithm:

# %%
n = [1, 4, 9, 16, 25, 100, 10000]
k = [1, 2, 3, 4, 5, 0, 10000]
answer = [1, 6, 84, 1820, 53130, 1, 1]

for (_n, _k, _answer) in zip(n, k, answer):
    i = binomialCoeff_recursive(_n , _k)
    print("[Output] Value of C(%d,%d) is (%d)" %(_n, _k , i))
    assert i == _answer, "The result of your algorithm is %d where n=%d, k=%d. The right answer is %d" %(i, _n, _k, _answer)

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()

assert binomialCoeff_recursive(36, 7) == 8347680

print("%s seconds" % (time.time() - start_time))

# %%



