#Not time efficient
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        for i in nums[:]:
            nums.remove(i)
            if i in nums:
                return True

        return False

#best way
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)
    #set removes the duplicates so compare with len of list to see if its different


#sorting way sacrificing time for space
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums.sort()
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                return True
        return False