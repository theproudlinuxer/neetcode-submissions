class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        result = []
        # intuition:
        # stay in direction if not boundary / visited
    
        # encoding directions (from solution)
        # right, bottom, left, up
        # dir = [[1, 0], [0, -1], [-1, 0], [0, 1]]
        # not the same as graph coordinates
        dir = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        d = 0 # direction: right; use d%4 for the intuition
    
        def changedir():
            nonlocal d
            d = (d+1) % 4
    
        def isNextInvalid(i, j):
            # does both:
            # check the next coord in same direction + checks visited
            ni = i + dir[d][0]
            nj = j + dir[d][1]
            return ni not in range(0, m) or nj not in range(0, n) or (ni, nj) in visited
        
        visited = set()
        def visit(i, j):
            visited.add((i,j))
            result.append(matrix[i][j])
    
        i, j = 0, 0
        # visit the first element initially
        visit(i, j)

        while len(visited) < m * n:
            if isNextInvalid(i, j):
                changedir()
            i = i + dir[d][0]
            j = j + dir[d][1]
            
            visit(i, j)
            # print(i, j, result)
    
        return result