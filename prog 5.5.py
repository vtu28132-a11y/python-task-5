def find_peaks(A, n):
    peaks = []
    for i in range(n):
        # First element condition
        if i == 0 and n > 1 and A[i] >= A[i + 1]:
            peaks.append(A[i])
        # Last element condition
        elif i == n-1 and n > 1 and A[i] >= A[i - 1]:
            peaks.append(A[i])
        # Middle elements condition
        elif 0 < i < n - 1 and A[i] >= A[i - 1] and A[i] >= A[i + 1]:
            peaks.append(A[i])
        # Special case: if only one element
        elif n == 1:
            peaks.append(A[i])
    return peaks
# Main Program
n = int(input("Enter number of elements: "))
A = list(map(int, input("Enter elements: ").split()))
peaks = find_peaks(A, n)
print("Peak elements:",*peaks)
