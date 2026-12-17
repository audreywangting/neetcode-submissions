class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # O(1) space -> turn array into linked list
        # value as index, find the ring
        # use slow & fast ptr, 形成 linked list cycle
        # floyd's algo
            # phase 1: to get 第一次相遇點
            # phase 2: to get 入口（即duplicate number）從起點和第一次相遇點同時出發，以相同速度前進，直到兩者在入口相遇
        slow = nums[0]
        fast = nums[0]

        # phase 1
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]] # 一次走兩步
            if slow == fast:
                break

        # phase 2
        slow = nums[0] # 讓slow回到原點
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow




