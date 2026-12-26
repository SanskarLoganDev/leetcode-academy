# 3842. Toggle Light Bulbs

# You are given an array bulbs of integers between 1 and 100.

# There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.

# For each element bulbs[i] in the array bulbs:

# If the bulbs[i]th light bulb is currently off, switch it on.
# Otherwise, switch it off.
# Return the list of integers denoting the light bulbs that are on in the end, sorted in ascending order. If no bulb is on, return an empty list.

# Example 1:

# Input: bulbs = [10,30,20,10]

# Output: [20,30]

# Explanation:

# The bulbs[0] = 10th light bulb is currently off. We switch it on.
# The bulbs[1] = 30th light bulb is currently off. We switch it on.
# The bulbs[2] = 20th light bulb is currently off. We switch it on.
# The bulbs[3] = 10th light bulb is currently on. We switch it off.
# In the end, the 20th and the 30th light bulbs are on.

# Example 2:

# Input: bulbs = [100,100]

# Output: []

# Explanation:

# The bulbs[0] = 100th light bulb is currently off. We switch it on.
# The bulbs[1] = 100th light bulb is currently on. We switch it off.
# In the end, no light bulb is on.
 

# Constraints:

# 1 <= bulbs.length <= 100
# 1 <= bulbs[i] <= 100

# time complexity: O(N + KlogK) where N is number of bulbs and K is the ones that are on at the end
# space complexity: O(N) worst case
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggle = {}
        for b in bulbs:
            if b not in toggle:
                toggle[b] = True
            else:
                if toggle[b]:
                    toggle[b] = False
                else:
                    toggle[b] = True
        res = [b for b in toggle if toggle[b]]
        res.sort()
        return res
    
# Optimized solution
# time complexity: O(N) to toggle N bulbs
# space complexity: O(100) = O(1)

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggle = [0]*101
        for b in bulbs:
            toggle[b] = toggle[b]^1 # XOR with 1 gives toggle 1^1 = 0 and 0^1 give 1
        return [i for i in range(1, 101) if toggle[i]==1]