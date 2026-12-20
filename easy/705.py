class MyHashSet:
    # 키를 버킷 수로 나눈 나머지로 버킷을 정하고, 같은 버킷에 모인 키는 리스트로 이어 둔다
    # 시간 복잡도: 모든 연산 평균 O(1)

    def __init__(self):
        self.buckets = [[] for _ in range(1009)]  # 소수 개수의 버킷이 키를 고르게 나눈다

    def add(self, key: int) -> None:
        bucket = self.buckets[key % len(self.buckets)]
        if key not in bucket:
            bucket.append(key)

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % len(self.buckets)]
        if key in bucket:
            bucket.remove(key)

    def contains(self, key: int) -> bool:
        return key in self.buckets[key % len(self.buckets)]
