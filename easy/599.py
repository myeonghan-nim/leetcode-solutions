class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        # list1의 문자열 위치를 사전에 담아 두고, list2를 훑으며 공통 문자열의 위치 합이 가장 작은 것들을 모은다
        # 시간 복잡도: O(n + m)
        index1 = {word: i for i, word in enumerate(list1)}
        best_sum = float('inf')
        answer = []
        for j, word in enumerate(list2):
            if word not in index1:
                continue
            index_sum = index1[word] + j
            if index_sum < best_sum:
                best_sum = index_sum
                answer = [word]
            elif index_sum == best_sum:
                answer.append(word)
        return answer
