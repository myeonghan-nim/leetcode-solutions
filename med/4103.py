class Solution:
    def canRemoveAll(self, types: List[int], colors: List[int], groupSize: List[int]) -> bool:
        # 스택으로 같은 타입과 색이 이어진 개수를 세다가 groupSize만큼 차면 바로 지운다. 지울 수 있는 묶음이 겹쳐도 어느 쪽을 지우든 남는 배열이 같아서, 지우는 순서는 결과를 바꾸지 않는다
        # 시간 복잡도: O(n)
        runs = []  # [타입, 색, 이어진 개수]
        for kind, color in zip(types, colors):
            if runs and runs[-1][0] == kind and runs[-1][1] == color:
                runs[-1][2] += 1
            else:
                runs.append([kind, color, 1])
            if runs[-1][2] == groupSize[kind]:
                runs.pop()
        return not runs
