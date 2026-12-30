
import math

SPEED = 10**8
n = 1000000

# M1: Duplicate Detector
def duplicate_detector(products):
    count = 0
    duplicates = []

    for i in range(len(products) - 1):
        for j in range(i + 1, len(products)):
            count += 1
            if products[i] == products[j]:
                duplicates.append(j)

    return count, duplicates


# M2: API Rate Limiter
def rate_limiter(n):
    i = 1
    count = 0

    while i < n:
        count += i
        i *= 2

    return count


# M3 S1: Linear Search
def linear_search(arr, key):
    count = 0

    for x in arr:
        count += 1
        if x == key:
            return count

    return count


# M3 S2: Binary Search
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    count = 0

    while low <= high:
        mid = (low + high) // 2
        count += 1

        if arr[mid] == key:
            return count
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return count


# M4 Current Design
def current_m4(n):
    if n == 1:
        return 1
    return 4 * current_m4(n // 2) + n


# M4 Proposed Design
def proposed_m4(n):
    if n == 1:
        return 1
    return 2 * proposed_m4(n // 2) + n


# M5 Sales Analytics
def sales_m5(n):
    if n == 1:
        return 1
    return 2 * sales_m5(n // 2) + n * math.log2(n)


# Calculate theoretical running time
def show_time(name, operations):
    seconds = operations / SPEED
    print(name)
    print("Operations:", f"{operations:,.0f}")
    print("Time:", f"{seconds:.6f} seconds")
    print()


print("SHOPSPHERE SCALABILITY AUDIT")
print("=" * 40)

# M1 demonstration
products = [
    ("Phone", "Seller1"),
    ("Laptop", "Seller2"),
    ("Phone", "Seller1"),
    ("Tablet", "Seller3")
]

count, duplicates = duplicate_detector(products)

print("\nM1 Duplicate Detector")
print("Comparisons:", count)
print("Duplicates:", duplicates)

# M2
print("\nM2 API Rate Limiter")
print("Operations for 1024:", rate_limiter(1024))

# M3
arr = list(range(n))

print("\nM3 Product Search")
print("Linear Search:", linear_search(arr, n - 1))
print("Binary Search:", binary_search(arr, n - 1))

# M4
print("\nM4 Recommendation Engine")
print("Current:", current_m4(n))
print("Proposed:", proposed_m4(n))

# M5
print("\nM5 Sales Analytics")
print("Operations:", round(sales_m5(n)))

# Performance comparison
print("\nPERFORMANCE EVALUATION")
print("=" * 40)

show_time("M1", n * (n - 1) // 2)
show_time("M2", rate_limiter(n))
show_time("M3 S2", binary_search(arr, n - 1))
show_time("M4 Current", current_m4(n))
show_time("M4 Proposed", proposed_m4(n))
show_time("M5", sales_m5(n))
