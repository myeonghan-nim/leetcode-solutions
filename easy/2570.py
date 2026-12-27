class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        # 두 배열이 id 순으로 정렬되어 있으므로, 두 포인터로 id가 작은 쪽부터 옮겨 담고 id가 같으면 값을 더해 하나로 담는다. 한쪽이 끝나면 다른 쪽의 나머지를 그대로 붙인다
        # 시간 복잡도: O(n + m)
        result = []
        i = j = 0
        while i < len(nums1) and j < len(nums2):
            id1, value1 = nums1[i]
            id2, value2 = nums2[j]
            if id1 == id2:
                result.append([id1, value1 + value2])
                i += 1
                j += 1
            elif id1 < id2:
                result.append(nums1[i])
                i += 1
            else:
                result.append(nums2[j])
                j += 1
        return result + nums1[i:] + nums2[j:]
