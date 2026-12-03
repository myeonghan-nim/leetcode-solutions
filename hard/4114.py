class Solution:
    def countConsistent(self, nums: List[int]) -> int:
        # AND는 최솟값보다 클 수 없으므로 조건은 '모든 원소가 최솟값의 비트를 전부 가진다'와 같다. 각 원소를 가장 왼쪽 최솟값으로 삼을 때 양쪽으로 뻗을 수 있는 범위를 단조 스택으로 구해 곱한다
        # 시간 복잡도: O(n)
        n = len(nums)
        left = [-1] * n  # left[i] = i의 왼쪽에서 nums[i]의 비트를 다 갖지 못했거나 값이 같은 가장 가까운 인덱스
        stack = []
        for i, num in enumerate(nums):
            # 꺼내는 원소가 가로막던 구간의 원소는 모두 그 원소의 비트를 다 가지므로 num의 비트도 다 가진다. 그래서 한꺼번에 건너뛰어도 된다
            while stack and nums[stack[-1]] != num and nums[stack[-1]] & num == num:
                stack.pop()
            left[i] = stack[-1] if stack else -1
            stack.append(i)

        count = 0
        stack = []
        for i in range(n - 1, -1, -1):
            num = nums[i]
            while stack and nums[stack[-1]] & num == num:  # 값이 같은 원소는 오른쪽으로만 넘어가게 해서 같은 부분 배열을 두 번 세지 않는다
                stack.pop()
            right = stack[-1] if stack else n
            stack.append(i)
            count += (i - left[i]) * (right - i)
        return count
