class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]

sol = Solution()
print(f'The center of the node is: {sol.findCenter(edges = [[1, 2], [2, 3], [4, 2]])}')