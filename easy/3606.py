class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        # 조건에 맞는 쿠폰만 (업종, 코드)로 모아 정렬한다. 정해진 업종 순서가 알파벳 순서와 같아 그대로 정렬하면 된다. L은 코드의 길이다
        # 시간 복잡도: O(n·L log n)
        categories = {"electronics", "grocery", "pharmacy", "restaurant"}
        valid = []
        for coupon, category, active in zip(code, businessLine, isActive):
            # isalnum은 밑줄을 허용하지 않으므로 밑줄을 영문자로 바꿔 검사한다. 빈 문자열이면 False가 나온다
            if active and category in categories and coupon.replace("_", "a").isalnum():
                valid.append((category, coupon))
        return [coupon for _, coupon in sorted(valid)]
