class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # O(n^2)

        # for i in range(len(nums)): 
        #     for j in range(i + 1, len(nums)): 
        #         if nums[i] + nums[j] == target: 
        #             return [i, j]
        
        # O(n)
        # number:index
        seen_map = {}

        for index, value in enumerate(nums): 
            complement = target - value
            if complement in seen_map: 
                return [seen_map[complement], index]
            seen_map[value] = index

