class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        l, r = 0, len(height) - 1
        lmax, rmax = height[l], height[r]

        while l < r:
            if rmax > lmax:
                l += 1
                lmax = max(height[l], lmax)
                water = lmax - height[l]
                res += water
            else:
                r -= 1
                rmax = max(height[r], rmax)
                water = rmax - height[r]
                res += water

        return res