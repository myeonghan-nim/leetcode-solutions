class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # 줄은 계속 돌기 때문에 순서는 상관없고, 맨 위 샌드위치를 원하는 학생이 남아 있는지만 중요하다. 원하는 학생이 없는 샌드위치가 나오면 남은 학생은 모두 먹지 못한다
        # 시간 복잡도: O(n)
        remaining = [students.count(0), students.count(1)]
        for sandwich in sandwiches:
            if remaining[sandwich] == 0:
                break
            remaining[sandwich] -= 1
        return sum(remaining)
