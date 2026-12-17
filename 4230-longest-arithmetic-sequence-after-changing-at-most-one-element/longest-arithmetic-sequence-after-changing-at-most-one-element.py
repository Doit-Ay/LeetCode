from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        # diff[i] holds the difference between adjacent elements: nums[i] - nums[i - 1]
        diff = [0] * n
        for i in range(1, n):
            diff[i] = nums[i] - nums[i - 1]

        # prefix_len[i]: length of the longest arithmetic subarray ending at index i
        # (using the natural differences, no modification involved)
        prefix_len = [2] * n
        # suffix_len[i]: length of the longest arithmetic subarray starting at index i
        suffix_len = [2] * n
        prefix_len[0] = suffix_len[n - 1] = 1

        # Build prefix_len from left to right:
        # if the current difference equals the previous one, we can extend the run.
        for i in range(2, n):
            if diff[i] == diff[i - 1]:
                prefix_len[i] = prefix_len[i - 1] + 1

        # Build suffix_len from right to left:
        # if the next difference equals the one after it, we can extend the run.
        for i in range(n - 3, -1, -1):
            if diff[i + 1] == diff[i + 2]:
                suffix_len[i] = suffix_len[i + 1] + 1

        # The answer is at least 3 (we can always form a length-3 arithmetic
        # sequence by modifying one element when n >= 3).
        ans = 3
        for i in range(n):
            # Case 1: longest run that does not modify anything.
            ans = max(ans, prefix_len[i], suffix_len[i])

            # Case 2: modify the element at index i to a value beyond the boundary,
            # effectively extending an existing run by one element (the modified one).
            if i > 0:
                # Extend the prefix run ending at i - 1 by appending a modified element.
                ans = max(ans, prefix_len[i - 1] + 1)
            if i + 1 < n:
                # Extend the suffix run starting at i + 1 by prepending a modified element.
                ans = max(ans, suffix_len[i + 1] + 1)

            # Case 3: modify the middle element nums[i] so that nums[i-1], nums[i], nums[i+1]
            # form an arithmetic progression. This requires nums[i] to become the average
            # of its neighbors, so nums[i+1] - nums[i-1] must be even.
            if 0 < i < n - 1:
                gap = nums[i + 1] - nums[i - 1]
                if gap % 2 == 0:
                    step = gap // 2  # the required common difference around index i
                    length = 3       # the central triple nums[i-1], (modified)nums[i], nums[i+1]

                    # Merge with the arithmetic run on the left side if the step matches.
                    if i > 1 and step == diff[i - 1]:
                        length += prefix_len[i - 1] - 1
                    # Merge with the arithmetic run on the right side if the step matches.
                    if i < n - 2 and step == diff[i + 2]:
                        length += suffix_len[i + 1] - 1

                    ans = max(ans, length)

        return ans
