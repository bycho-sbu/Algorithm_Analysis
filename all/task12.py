# A movie star wants to the select the maximum number of starring roles 
# such that no two jobs require his presence at the same time.

# ex)
# Input: [(0,1),(1,2),(2,3),(5,10)]
# Output: 4
# Input: [(0,1),(1,2),(2,3),(2,10)]
# Output: 3

def scheduleStar(self, meetings):
    ### BEGIN SOLUTION
    # earliest end job first
    meetings.sort(key = lambda x: x[1])
    jobCnt = 0
    prevEnd = float("-inf") 
    for start, end in meetings:
        if prevEnd <= start:
            jobCnt +=1
            prevEnd = end
    return jobCnt
            
    ### END SOLUTION
