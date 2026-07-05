# sum of two (leet code)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            for j in range (i+1,len(nums)):
                summ = nums[i]+nums[j]
                if summ == target:
                    return (i,j)
#duplicate no.
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
       for i in range(len(nums)):
        for j in range(i+1,len(nums)):
             if nums[i] == nums[j]:
                return True
       else:
         return False
#anagram
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted (s) == sorted (t):
            return True
        else:
            return False        
        
