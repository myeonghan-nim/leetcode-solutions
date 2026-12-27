class Solution:
    def distMoney(self, money: int, children: int) -> int:
        # 먼저 모두에게 1달러씩 주고, 남은 돈으로 7달러씩 더 얹어 8달러를 받는 아이를 최대한 만든다. 그 뒤 규칙에 어긋나는 두 경우에만 한 명을 줄인다
        # 시간 복잡도: O(1)
        if money < children:
            return -1
        money -= children
        count = min(money // 7, children)
        money -= 7 * count
        remaining_children = children - count
        # 모두가 8달러인데 돈이 남으면 누군가 더 받아야 하고, 한 명만 남았는데 3달러가 남으면 그 아이가 4달러를 받게 된다
        if (remaining_children == 0 and money > 0) or (remaining_children == 1 and money == 3):
            count -= 1
        return count
