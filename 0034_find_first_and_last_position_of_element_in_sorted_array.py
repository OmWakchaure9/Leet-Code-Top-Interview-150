class Solution:
    def searchRange(self, nums, target):
        def findPosition(first):
            left = 0
            right = len(nums) - 1
            position = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    position = mid

                    if first:
                        right = mid - 1
                    else:
                        left = mid + 1

                elif nums[mid] < target:
                    left = mid + 1

                else:
                    right = mid - 1

            return position

        start = findPosition(True)
        end = findPosition(False)

        return [start, end]
