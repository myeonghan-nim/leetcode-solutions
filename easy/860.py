class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # 5달러와 10달러 지폐 수만 세고, 20달러를 받으면 쓸 곳이 적은 5달러를 아끼려고 10달러부터 거슬러 준다
        # 시간 복잡도: O(n)
        fives = tens = 0
        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                fives -= 1
                tens += 1
            elif tens:
                tens -= 1
                fives -= 1
            else:
                fives -= 3
            if fives < 0:
                return False
        return True
