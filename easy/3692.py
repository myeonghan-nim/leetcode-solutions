class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        # 글자를 나온 횟수별로 묶고 (묶음의 크기, 횟수)가 가장 큰 묶음을 고른다. 크기가 같으면 횟수가 큰 쪽이 저절로 뽑힌다
        # 시간 복잡도: O(n)
        groups = defaultdict(list)
        for char, freq in Counter(s).items():
            groups[freq].append(char)
        majority_freq = max(groups, key=lambda freq: (len(groups[freq]), freq))
        return "".join(groups[majority_freq])
