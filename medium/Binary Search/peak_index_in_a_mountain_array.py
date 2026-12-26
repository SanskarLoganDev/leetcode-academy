# 852. Peak Index in a Mountain Array

# You are given an integer mountain array arr of length n where the values increase to a peak element and then decrease.

# Return the index of the peak element.

# Your task is to solve it in O(log(n)) time complexity.

# Example 1:

# Input: arr = [0,1,0]

# Output: 1

# Example 2:

# Input: arr = [0,2,1,0]

# Output: 1

# Example 3:

# Input: arr = [0,10,5,2]

# Output: 1

# Constraints:

# 3 <= arr.length <= 105
# 0 <= arr[i] <= 106
# arr is guaranteed to be a mountain array.

# time complexity: O(logn)
# space complexity: O(1)

class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        l = 0
        r = len(arr)-1
        while l<r:
            mid = (l+r)//2
            if arr[mid-1]<arr[mid]>arr[mid+1]: # here there is an explicit check for mid, thats why code runs for while l<r and while l<=r; 
                # but since r = mid, while l<r is favorable to avoid infinite loops
                return mid
            if arr[mid]<=arr[mid+1]: # since l = 0, we cannot have arr[mid-1]<=arr[mid]<=arr[mid+1] as if mid reaches l, mid-1 is out of bounds
                l = mid+1
            elif arr[mid]>=arr[mid+1]:
                r = mid # since we are looking for largest, and in this condition mid index itself could have the largest element here
   
# Alternate solution; same complexity
# here we changed the l and r bounds to check the slopes more comfortably and a simpler logic             
class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        l = 1
        r = len(arr)-2
        while l<=r:
            mid = (l+r)//2
            if arr[mid-1]<arr[mid]>arr[mid+1]:
                return mid
            if arr[mid-1]<=arr[mid]<=arr[mid+1]:
                l = mid+1
            elif arr[mid-1]>=arr[mid]>=arr[mid+1]:
                r = mid-1
            
            