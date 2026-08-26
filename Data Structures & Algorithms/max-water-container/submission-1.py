class Solution:
    def maxArea(self, height: List[int]) -> int:
        i,j = 0,len(height)-1
        n = len(height)
        maxarea = 0
        
        smaller_i_j = lambda i,j: height[i]<height[j]
        # starting. marking second pointer as changed, so that area calculates somehow
        changed = j

        while i<j:
            small = i if smaller_i_j(i,j) else j
            area = height[small] * abs(i-j)
            maxarea = area if area>maxarea else maxarea
            # print(f"i:{i} j:{j} {height[i]} {height[j]} {area}")
            if smaller_i_j(i, j):
                i+=1
                changed = i
            else:
                j-=1
                changed = j
            
        return maxarea 