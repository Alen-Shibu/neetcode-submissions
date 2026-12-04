class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []
        output = []

        for i, num in enumerate(nums):
            if i == 0:
                prefix.append(num)
                continue
            prefix.append(prefix[i-1] * num)

        for i, num in enumerate(reversed(nums)):
            if i == 0:
                postfix.append(num)
                continue
            postfix.append(postfix[i-1] * num)

        postfix.reverse()

        for i, num in enumerate(nums):
            if i == 0:
                output.append(postfix[i+1])
                continue
            if i == len(nums)-1:
                output.append(prefix[i-1])
                continue
            output.append(prefix[i-1] * postfix[i+1])

        return output