class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        answer = []
        visited = [False] * len(nums)

        def dfs(arr: str):
            if len(arr) == len(nums):
                answer.append(arr)
            for i in range(len(nums)):
                if not visited[i]:
                    visited[i] = True
                    dfs(arr+[nums[i]])
                    visited[i] = False

        dfs([])

        return answer