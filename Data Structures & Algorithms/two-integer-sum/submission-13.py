class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        U:
            I: list of ints
            O: tuple
            C: i!=j
            E:Empty list
        '''

        # have a dict for pair 
        pairMap = {} # key = number in arr, value = index 

        for i in range(len(nums)):
            if(target - nums[i] in pairMap):
                return [pairMap[target - nums[i]], i]
            pairMap[nums[i]] = i


        return -1
