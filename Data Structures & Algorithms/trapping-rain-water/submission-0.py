class Solution:
    def trap(self, height: List[int]) -> int:
        # two pointers
        # keep: 1. prefix max 2. suffix max, get min
        # minus current bar height
        # get the area, sum up
        result = 0
        # 1. prefix
        pre = [0] * len(height) # 0, 2, 2, 3, 3, 3, 3, 3, 3, 3
        pre[0] = height[0]
        for i in range(1, len(pre)):
            pre[i] = max(pre[i-1], height[i])

        # 2. suffix
        suf = [0] * len(height) # 3, 3, 3, 3, 3, 3, 3, 3, 2, 1
        suf[-1] = height[-1]
        for i in range(len(height)-2, -1, -1):
            suf[i] = max(suf[i+1], height[i])

        # 3. cal
        for i in range(len(height)):
            rain = min(pre[i], suf[i])
            area = rain - height[i]
            result += area

        return result

