# 410. Split Array Largest Sum
# Neetcode 250

# Given an integer array nums and an integer k, split nums into k non-empty subarrays such that the largest sum of any subarray is minimized.

# Return the minimized largest sum of the split.

# A subarray is a contiguous part of the array.

# Example 1:

# Input: nums = [7,2,5,10,8], k = 2
# Output: 18
# Explanation: There are four ways to split nums into two subarrays.
# The best way is to split it into [7,2,5] and [10,8], where the largest sum among the two subarrays is only 18.

# Example 2:

# Input: nums = [1,2,3,4,5], k = 2
# Output: 9
# Explanation: There are four ways to split nums into two subarrays.
# The best way is to split it into [1,2,3] and [4,5], where the largest sum among the two subarrays is only 9.
 

# Constraints:

# 1 <= nums.length <= 1000
# 0 <= nums[i] <= 106
# 1 <= k <= min(50, nums.length)

# Time complexity: O(n * 2ⁿ)
# Space complexity: O(n)

# - n = len(nums) — total number of elements in the array.
# - k = total number of subarrays we need to create.
# - m = number of subarrays we still need to create during recursion.

# 1. Time complexity: O(n² × k)
# For memoized DP problems, we generally calculate time complexity using:
# Time complexity = Number of unique states x Work per state
# Step 1: Calculate the number of unique states
# Look at our recursive function:
# def dfs(i, m):

# Our memoization key is:
# key = (i, m)

# There are two variables that define our DP state:
# Variable	Possible values	 Number of possibilities
# i	           0 to n-1	          O(n)
# m	           1 to k	          O(k)
# Therefore, the maximum number of unique states is:

# O(n) * O(k) = O(nk)

# Step 2: Calculate the work done per state
# Inside each recursive call, we have:
# for j in range(i, len(nums) - m + 1):
#     curSum += nums[j]

#     maxSum = max(curSum, dfs(j + 1, m - 1))
#     res = min(res, maxSum)

#     if curSum > res:
#         break

# This loop tries every possible ending position for the current subarray.

# Using our example:
# dfs(0,3):
#     j=0 -> [7]
#     j=1 -> [7,2]
#     j=2 -> [7,2,5]

# dfs(1,2):
#     j=1 -> [2]
#     j=2 -> [2,5]
#     j=3 -> [2,5,10]

# dfs(2,2):
#     j=2 -> [5]
#     j=3 -> [5,10]

# In the worst case, each unique state can execute the loop approximately n times.

# Therefore:
# Work per state = O(n)
# Each iteration performs constant-time operations, apart from recursive calls whose computations are accounted for through memoization.
# Step 3: Combine both
# Number of unique states = O(n × k)
# Work per state          = O(n)

# Total time = O(n × k) × O(n)
#            = O(n² × k)

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        memo = {}
        def dfs(i, m):
            if m==1:
                return sum(nums[i:])
            if (i, m) in memo:
                return memo[(i, m)]
            res = float("inf")
            curSum = 0
            for j in range(i, len(nums)-m+1):
                curSum += nums[j]
                maxSum = max(curSum, dfs(j+1, m-1))
                res = min(res, maxSum)
                if curSum > res:
                    break
            memo[(i, m)] = res
            return res
        return dfs(0, k)
    
# Explanations
# 1. Why len(nums) - m + 1 in the for loop?
# for j in range(i, len(nums) - m + 1):
# Remember what each variable represents:
# - i: Starting index of the current subarray.
# - j: Ending index of the current subarray.
# - m: Number of subarrays we still need to create, including the current one.
# The purpose of len(nums) - m + 1 is to ensure that enough elements remain to create the remaining non-empty subarrays.


# 2. Why do we take max() and then min()?
# maxSum = max(curSum, dfs(j + 1, m - 1))res = min(res, maxSum)

# These two operations serve entirely different purposes.
# - max() evaluates the current splitting decision.
# - min() chooses the optimal decision among all possible splits.
# First, understand what the recursive call returns
# dfs(j + 1, m - 1)

# Returns the minimum possible largest subarray sum when optimally splitting the remaining array into m-1 subarrays.

# Meanwhile:
# curSum

# Represents the sum of the current subarray that we have chosen.

# We must combine these two results.


# Dry run: nums=[7,2,5,10,8], m=3, n=5
# dfs(i,m) = minimum largest sum when splitting nums[i:] into m subarrays
# dp={}

# CALL dfs(0,3)
# Remaining=[7,2,5,10,8], m=3
# Not in memo -> res=inf, curSum=0
# range(0,5-3+1)=range(0,3) -> j=0,1,2

# j=0: Current subarray=[7], curSum=0+7=7
# maxSum=max(7,dfs(1,2))
#
#     CALL dfs(1,2)
#     Remaining=[2,5,10,8], m=2
#     Not in memo -> res=inf, curSum=0
#     range(1,5-2+1)=range(1,4) -> j=1,2,3
#
#     j=1: Current subarray=[2], curSum=0+2=2
#     maxSum=max(2,dfs(2,1))
#         CALL dfs(2,1)
#         m==1 -> return sum([5,10,8])=23
#     maxSum=max(2,23)=23
#     res=min(inf,23)=23
#     curSum>res -> 2>23 -> False
#     Partition=[2] | [5,10,8], largest sum=23
#
#     j=2: Current subarray=[2,5], curSum=2+5=7
#     maxSum=max(7,dfs(3,1))
#         CALL dfs(3,1)
#         m==1 -> return sum([10,8])=18
#     maxSum=max(7,18)=18
#     res=min(23,18)=18
#     curSum>res -> 7>18 -> False
#     Partition=[2,5] | [10,8], largest sum=18
#
#     j=3: Current subarray=[2,5,10], curSum=7+10=17
#     maxSum=max(17,dfs(4,1))
#         CALL dfs(4,1)
#         m==1 -> return sum([8])=8
#     maxSum=max(17,8)=17
#     res=min(18,17)=17
#     curSum>res -> 17>17 -> False
#     Partition=[2,5,10] | [8], largest sum=17
#
#     Loop ends -> dp[(1,2)]=17, return 17
#
# Back to dfs(0,3), j=0:
# maxSum=max(7,17)=17
# res=min(inf,17)=17
# curSum>res -> 7>17 -> False
# Optimal partition for this choice=[7] | [2,5,10] | [8]
# Subarray sums=[7,17,8], largest sum=17

# j=1: Current subarray=[7,2], curSum=7+2=9
# maxSum=max(9,dfs(2,2))
#
#     CALL dfs(2,2)
#     Remaining=[5,10,8], m=2
#     Not in memo -> res=inf, curSum=0
#     range(2,5-2+1)=range(2,4) -> j=2,3
#
#     j=2: Current subarray=[5], curSum=0+5=5
#     maxSum=max(5,dfs(3,1))
#         CALL dfs(3,1)
#         m==1 -> return sum([10,8])=18
#     maxSum=max(5,18)=18
#     res=min(inf,18)=18
#     curSum>res -> 5>18 -> False
#     Partition=[5] | [10,8], largest sum=18
#
#     j=3: Current subarray=[5,10], curSum=5+10=15
#     maxSum=max(15,dfs(4,1))
#         CALL dfs(4,1)
#         m==1 -> return sum([8])=8
#     maxSum=max(15,8)=15
#     res=min(18,15)=15
#     curSum>res -> 15>15 -> False
#     Partition=[5,10] | [8], largest sum=15
#
#     Loop ends -> dp[(2,2)]=15, return 15
#
# Back to dfs(0,3), j=1:
# maxSum=max(9,15)=15
# res=min(17,15)=15
# curSum>res -> 9>15 -> False
# Optimal partition for this choice=[7,2] | [5,10] | [8]
# Subarray sums=[9,15,8], largest sum=15

# j=2: Current subarray=[7,2,5], curSum=9+5=14
# maxSum=max(14,dfs(3,2))
#
#     CALL dfs(3,2)
#     Remaining=[10,8], m=2
#     Not in memo -> res=inf, curSum=0
#     range(3,5-2+1)=range(3,4) -> j=3
#
#     j=3: Current subarray=[10], curSum=0+10=10
#     maxSum=max(10,dfs(4,1))
#         CALL dfs(4,1)
#         m==1 -> return sum([8])=8
#     maxSum=max(10,8)=10
#     res=min(inf,10)=10
#     curSum>res -> 10>10 -> False
#     Partition=[10] | [8], largest sum=10
#
#     Loop ends -> dp[(3,2)]=10, return 10
#
# Back to dfs(0,3), j=2:
# maxSum=max(14,10)=14
# res=min(15,14)=14
# curSum>res -> 14>14 -> False
# Optimal partition for this choice=[7,2,5] | [10] | [8]
# Subarray sums=[14,10,8], largest sum=14

# End of dfs(0,3):
# dp[(0,3)]=14
# dp={(1,2):17, (2,2):15, (3,2):10, (0,3):14}
# return 14

# All possible partitions:
# [7]     | [2]     | [5,10,8] -> max(7,2,23)=23
# [7]     | [2,5]   | [10,8]   -> max(7,7,18)=18
# [7]     | [2,5,10]| [8]      -> max(7,17,8)=17
# [7,2]   | [5]     | [10,8]   -> max(9,5,18)=18
# [7,2]   | [5,10]  | [8]      -> max(9,15,8)=15
# [7,2,5] | [10]    | [8]      -> max(14,10,8)=14

# Final answer = min(23,18,17,18,15,14)=14