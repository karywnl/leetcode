class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq_map = {}
        for i in range(len(nums)):
            if nums[i] not in freq_map:
                freq_map[nums[i]] = 0
            freq_map[nums[i]] += 1

        sorted_freq_map = dict(sorted(freq_map.items(), key=lambda item : item[1]))
        keys = list(sorted_freq_map.keys())
        return keys[len(keys)-k:]
        