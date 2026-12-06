class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # 후보를 정렬하고 앞에서부터 하나씩 골라 가는 백트래킹이다. 같은 자리에서 같은 값을 두 번 시작점으로 삼지 않으면, 값이 같은 후보가 여럿 있어도 같은 조합이 두 번 나오지 않는다
        # 시간 복잡도: 최악 O(2^n), 후보마다 넣거나 빼는 두 가지 경우가 있다
        candidates.sort()
        result = []
        chosen = []

        def choose(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(chosen[:])
                return
            for index in range(start, len(candidates)):
                candidate = candidates[index]
                if candidate > remaining:
                    break  # 정렬되어 있으므로 뒤의 후보도 모두 넘친다
                if index > start and candidate == candidates[index - 1]:
                    continue  # index == start일 때는 건너뛰지 않으므로 [1, 1]처럼 같은 값을 연달아 쓰는 조합은 그대로 만들어진다
                chosen.append(candidate)
                choose(index + 1, remaining - candidate)
                chosen.pop()

        choose(0, target)
        return result
