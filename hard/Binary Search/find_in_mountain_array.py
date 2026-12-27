# 1095. Find in Mountain Array
# Neetcode 250

# (This problem is an interactive problem.)

# You may recall that an array arr is a mountain array if and only if:

# arr.length >= 3
# There exists some i with 0 < i < arr.length - 1 such that:
# arr[0] < arr[1] < ... < arr[i - 1] < arr[i]
# arr[i] > arr[i + 1] > ... > arr[arr.length - 1]
# Given a mountain array mountainArr, return the minimum index such that mountainArr.get(index) == target. If such an index does not exist, return -1.

# You cannot access the mountain array directly. You may only access the array using a MountainArray interface:

# MountainArray.get(k) returns the element of the array at index k (0-indexed).
# MountainArray.length() returns the length of the array.
# Submissions making more than 100 calls to MountainArray.get will be judged Wrong Answer. Also, any solutions that attempt to circumvent the judge will result in disqualification.

# Example 1:

# Input: mountainArr = [1,2,3,4,5,3,1], target = 3
# Output: 2
# Explanation: 3 exists in the array, at index=2 and index=5. Return the minimum index, which is 2.

# Example 2:

# Input: mountainArr = [0,1,2,4,2,1], target = 3
# Output: -1
# Explanation: 3 does not exist in the array, so we return -1.
 

# Constraints:

# 3 <= mountainArr.length() <= 104
# 0 <= target <= 109
# 0 <= mountainArr.get(index) <= 109

# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

# Time Complexity: O(logN)
# Space complexity: O(1)

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        
        def binary_search(l, r): # ascending order: [2,6,8,9]
            while l<=r:
                mid = (l+r)//2
                middle = mountainArr.get(mid)
                if middle == target:
                    return mid
                if middle > target:
                    r = mid - 1
                else:
                    l = mid + 1
            return -1

        def rev_binary_search(l, r): # descending order: [9,6,3,1]
            while l<=r:
                mid = (l+r)//2
                middle = mountainArr.get(mid)
                if middle == target:
                    return mid
                if middle > target:
                    l = mid + 1
                else: # mountainArr.get(mid) < target
                    r = mid - 1
            return -1

        # function to calculate the middle or peak of mountain so that array can be divided into 2 sorted arrays
        def peak():
            l = 1
            r = mountainArr.length() - 2
            while l<=r:
                mid = (l+r)//2
                # we take them all here instead of the if statements to reduce the calls to mountainArr.get function
                left = mountainArr.get(mid-1)
                middle = mountainArr.get(mid)
                right = mountainArr.get(mid+1)
                if left < middle > right:
                    return mid

                elif left < middle < right:
                    l = mid + 1

                elif left > middle > right:
                    r = mid - 1

        peak_index = peak() 
        if mountainArr.get(peak_index) == target:
            return peak_index

        left = binary_search(0, peak_index)
        if left!=-1:
            return left
        right = rev_binary_search(peak_index+1, mountainArr.length() - 1)
        return right
        
