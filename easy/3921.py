class Solution:
    def scoreValidator(self, events: List[str]) -> List[int]:
        # 사건을 차례로 처리하다가 counter가 10이 되면 바로 멈춘다
        # 시간 복잡도: O(n)
        score = counter = 0
        for event in events:
            if event == "W":
                counter += 1
                if counter == 10:
                    break
            elif event in ("WD", "NB"):
                score += 1
            else:
                score += int(event)
        return [score, counter]
