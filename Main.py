size = int(input("Enter size of your array: "))
A = []
for i in range(size):
    inp = int(input("Give your array elements: "))
    A.append(inp)

for i in range(1, len(A)):
    value = A[i]

    j = i - 1
    while j >= 0 and value < A[j]:
        A[j + 1] = A[j]
        j -= 1
        A[j + 1] = value

print("Sorted array: ")
print(A)