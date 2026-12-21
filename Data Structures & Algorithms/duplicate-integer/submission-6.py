class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Create a set to store the numbers as seen and then compare with set
        # Completed in 2:30m 
        # T: O(n) ; S: O(n)

        seen = set()
        for i in range(len(nums)):
            if(nums[i] in seen):
                return True
            seen.add(nums[i])
        return False