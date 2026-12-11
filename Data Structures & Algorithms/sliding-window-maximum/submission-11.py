class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        dq = deque()

        for r, num in enumerate(nums):
            while dq and num >= nums[dq[-1]]:
                dq.pop()
            dq.append(r) 
            #[r-k+1,r]
            if dq and dq[0] <= r - k:
                dqp.popleft()
            
            if r - k + 1 >= 0:
                res.append(nums[dq[0]])
        return res
