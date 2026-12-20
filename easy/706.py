class MyHashMap:
    # 키를 버킷 수로 나눈 나머지로 버킷을 정하고, 같은 버킷에 모인 [키, 값] 쌍은 리스트로 이어 둔다
    # 시간 복잡도: 모든 연산 평균 O(1)

    def __init__(self):
        self.buckets = [[] for _ in range(1009)]  # 소수 개수의 버킷이 키를 고르게 나눈다

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[key % len(self.buckets)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for stored_key, value in self.buckets[key % len(self.buckets)]:
            if stored_key == key:
                return value
        return -1

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % len(self.buckets)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return
