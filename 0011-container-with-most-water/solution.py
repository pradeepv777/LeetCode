class Solution:
    def maxArea(self, height: list[int]) -> int:

        max_water = float("-inf")
        left = 0
        right = len(height) - 1
        while left < right:

            min_height = min(height[left], height[right])
            curr_max = min_height * (right - left )
            if curr_max > max_water:
                max_water = curr_max
            elif height[left] > height[right]:
                right -= 1
            else:
                left +=1

        return max_water 

        