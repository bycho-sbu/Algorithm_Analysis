import time
#from random import randint, shuffle
import collections
# Task 1-1
# Robot movement#


# Initially, there is a Robot at position (0, 0). Given a sequence of its moves, judge if this robot makes a circle, 
# which means it moves back to the original place. The move sequence is represented by a string. And each move is representing by a character. 
# The valid robot moves are R (Right), L (Left), U (Up) and D (down). The output should be true or false representing whether the robot makes a circle.#

# Input: "UD"
# Output: true
# Input: "LL"
# Output: false


def defineCircle(self, moves):
    ### BEGIN SOLUTION
    counterX = 0
    counterY = 0
    # for every character 
    # if the ch is up or right add one
    # if it is down or left minus one
    for ch in moves:
        if ch == 'R':
            counterX +=1
        elif ch == 'U':
            counterY +=1
        if ch == 'L':
            counterX -=1
        elif ch == 'D':
            counterY -=1
            
    return counterX == 0 and counterY == 0
    ### END SOLUTION

print(defineCircle(0,("RLRLUDUD")))

assert defineCircle(0,"RLRLUDUD") == True
assert defineCircle(0,"LLLLLL") == False
assert defineCircle(0,"UUUU") == False

start_time = time.time()
defineCircle(0,"RRRRUUUUUUUUUUUUUUUUULLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLUUUUUUUUUUDDDDDDDDDDDDDDDDDDDDDDDDRLLLLLLLLLLLRRRRRRRRRRRRRRRRRRRRRLLLLLLLLLLLLLLLRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLDDDDDDDDDDDDDDDDDDDUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUUU")
print("%s seconds" % (time.time() - start_time))