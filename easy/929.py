class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        # 로컬 이름에서 '+' 뒤를 버리고 '.'을 지운 뒤 도메인과 다시 붙여, 서로 다른 주소의 개수를 집합으로 센다. L은 주소 길이의 합이다
        # 시간 복잡도: O(L)
        unique = set()
        for email in emails:
            local, domain = email.split('@')
            unique.add(local.split('+')[0].replace('.', '') + '@' + domain)
        return len(unique)
