def sortedSquares(nums):
    n = len(nums)
    res = [0] * n
    I, r = 0, n - 1
    pos=n-1 # Fill from the end
    while I <= r:
        if abs(nums[1]) > abs(nums[r]):
            res[pos] = nums[1] * nums[1]
            I+=1
        else:
            res[pos] = nums[r] * nums[r]
            r-=1
        pos -= 1
    return res
#-------- Function Calling & Printing
nums1 = [-4, -1, 0, 3, 10]
nums2 = [-7, -3, 2, 3, 11]
print("Input:", nums1)
print("Output:", sortedSquares(nums1))
print("\nInput:", nums2)
print("Output:", sortedSquares(nums2))
