class Solution:
    def trap(self, height: List[int]) -> int:
        # for next i 
        # if r > l
        # water = min(l, maxl) - height[i]
        l, r = 0, len(height) - 1
        lmax, rmax = height[l], height[r]
        water = 0

        while l < r:
            if rmax > lmax:
                l += 1
                lmax = max(lmax, height[l])
                water += lmax - height[l]   
            else:
                r -= 1
                rmax = max(rmax, height[r])
                water += rmax - height[r]
        return water