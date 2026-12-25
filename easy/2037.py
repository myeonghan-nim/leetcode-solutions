class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        # 좌석과 학생을 각각 정렬해 같은 순번끼리 짝지으면 이동 거리의 합이 가장 작아진다
        # 시간 복잡도: O(n log n)
        return sum(abs(seat - student) for seat, student in zip(sorted(seats), sorted(students)))
