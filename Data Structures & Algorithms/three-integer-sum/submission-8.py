class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []

        nums.sort() # n log n 

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            if nums[i] > 0:
                break

            j, k = i + 1, len(nums) - 1
            while j < k:
                target = nums[i] + nums[j] + nums[k]

                if target < 0:
                    j += 1
                elif target > 0:
                    k -= 1

                else: 
                    if [nums[i], nums[j], nums[k]] not in res:
                        res.append([nums[i], nums[j], nums[k]])
                    
                    j += 1
                    k -= 1

        return res