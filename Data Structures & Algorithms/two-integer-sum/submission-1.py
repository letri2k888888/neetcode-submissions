class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict={}
        for i in range(len(nums)):
            pivot=target-nums[i]
            if pivot in dict:
                return [dict[pivot],i]
            dict[nums[i]]=i
            