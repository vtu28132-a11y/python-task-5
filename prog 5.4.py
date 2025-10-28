def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2 # Middle index
        if nums[mid] == target:
            return mid #Target found
        elif nums[mid] < target:
            left = mid + 1 #Search right half
        else:
            right = mid-1 # Search left half
    return -1 #Target not found
# Main Program
nums = list(map(int, input("Enter sorted elements: ").split()))
target = int(input("Enter target element: "))
result = binary_search(nums, target)
if result != -1:
    print(f"Target found at index {result}")
else:
    print("Target not found (-1)")
