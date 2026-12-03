class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i,num in enumerate(nums):
            second_number=target - num
            if second_number in seen:
                return[seen[second_number],i]
            seen[num]=i
        return[]