class Solution:
    def trap(self, height: List[int]) -> int:
        # two pointers method
        n = len(height)

        # once again, keeping at the ends
        l, r = 0, n-1
        i = 0

        trapped = [0 for _ in range(n)]
        res = 0

        smaller_i_j = lambda i,j: height[i] < height[j]

        maxL, maxR = height[l], height[r]
        
        while l<r:
            if maxL < maxR:
                # gets to the smaller max value (bottleneck)
                l += 1 # move pointer
                maxL = max(maxL, height[l]) # calculate new max
                res += maxL - height[l]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                res += maxR - height[r]
        return res