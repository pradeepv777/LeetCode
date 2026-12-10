class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        num_map = Counter(nums)
        for idx, count in num_map.items():
            if count > len(nums) // 2:
                return idx
                break
        
        