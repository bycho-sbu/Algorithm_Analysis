# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #8-2 |  Posted on 11/06 Due 11/13   |
# |:--|:--:|--:|
# 
# # Task #8-2
# 
# ## Binomial Coefficients problem
# 
# We have covered Binomial Coefficients problem in the class, in this programming practice, you need to practice what we have learned in the class. Most of the codes are available on the class slide, you may use the code from the slide. This week’s practice is to play with the dynamic programming then you can familiarize with the DP coding.
# 
# **Solve Binomial Coefficients problem using <ins>Dynamic Programming (2D array)</ins>.**

# %% [markdown]
# #### Write your algorithm here:

# %%
def binomialCoeff_DP2D(n, k):
    """
    :type n: integer
    :type k: integer
    :rtype: integer
    """
    ### BEGIN SOLUTION
    # 2d array with 0s
    C = [[0] * (k + 1) for _ in range(n + 1)]
    
    # calculate the binomial coefficients
    for i in range(n + 1):
        for j in range(min(i, k) + 1):
            # base case if nC0 = 1 or nCn = 1
            if j == 0 or j == i:
                C[i][j] = 1
            else:
                C[i][j] = C[i - 1][j - 1] + C[i - 1][j]
    
    return C[n][k]
    ### END SOLUTION

# %%
n = 5
k = 2
print(binomialCoeff_DP2D(n , k))

# %% [markdown]
# #### Check the algorithm:

# %%
n = [i*i for i in range(25)]
k = [i for i in range(25)]
answer = [1, 1, 6, 84, 1820, 53130, 1947792, 85900584, 4426165368, 260887834350, 17310309456440, 1276749965026536, 103619293824707388, 9176358300744339432, 880530516383349192480, 91005567811177478095440, 10078751602022313874633200, 1190739044344491048895397910, 149482492334195165714038760136, 19870867053543756004133247695400, 2788360983670896737872851072994080, 411887396336567398822620727355402190, 63887407766986865702182544710470036560, 10381758958529585222885358558747563185920, 1763783520005146433232953016554504214270600]
for (_n, _k, _answer) in zip(n, k, answer):
    i = binomialCoeff_DP2D(_n , _k)
    print("[Output] Value of C(%d,%d) is (%d)" %(_n, _k , i))
    assert i == _answer, "The result of your algorithm is %d where n=%d, k=%d. The right answer is %d" %(i, _n, _k, _answer)

# %% [markdown]
# #### Check the execution time:

# %%
import time

start_time = time.time()
assert binomialCoeff_DP2D(1000, 500) == 270288240945436569515614693625975275496152008446548287007392875106625428705522193898612483924502370165362606085021546104802209750050679917549894219699518475423665484263751733356162464079737887344364574161119497604571044985756287880514600994219426752366915856603136862602484428109296905863799821216320

print("%s seconds" % (time.time() - start_time))


