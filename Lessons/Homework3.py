# Package Loading System

MAX_PACKAGE_WEIGHT = 20

# 1. Ask user for the maximum number of items
while True:
    try:
        max_items = int(input("Enter the maximum number of items to be shipped: "))
        if max_items <= 0:
            print("Please enter a positive number.")
            continue
        break
    except:
        print("Invalid input! Please enter a number.")

package_weight = 0
package_number = 1
packages_sent = []
total_weight_sent = 0
items_entered = 0

print("\nEnter the weights of items (1–10 kg). Enter 0 to stop.\n")

# 2. Loop to enter item weights
while items_entered < max_items:
    try:
        weight = int(input(f"Enter weight of item #{items_entered + 1}: "))
    except:
        print("Invalid input! Please enter a number.")
        continue

    # 4. Stop when weight = 0
    if weight == 0:
        print("You entered 0. Ending input...")
        break

    # Check valid weight range
    if weight < 1 or weight > 10:
        print("Weight must be between 1 and 10 kg (or 0 to stop).")
        continue

    # 3. Check if the item fits in the current package
    if package_weight + weight > MAX_PACKAGE_WEIGHT:
        print(f"Package #{package_number} sent! (Total weight: {package_weight} kg)")
        packages_sent.append(package_weight)
        total_weight_sent += package_weight

        # Start a new package
        package_number += 1
        package_weight = weight
    else:
        package_weight += weight

    items_entered += 1

# Send last package if not empty
if package_weight > 0:
    print(f"Package #{package_number} sent! (Total weight: {package_weight} kg)")
    packages_sent.append(package_weight)
    total_weight_sent += package_weight

# 5. Show results
print("\n=== SUMMARY ===")
print("Number of packages sent:", len(packages_sent))
print("Total weight of packages sent:", total_weight_sent, "kg")

total_unused = len(packages_sent) * MAX_PACKAGE_WEIGHT - total_weight_sent
print("Total unused capacity:", total_unused, "kg")

# Find package with most unused space
if len(packages_sent) > 0:
    most_unused = 0
    most_unused_package = 0
    for i in range(len(packages_sent)):
        unused = MAX_PACKAGE_WEIGHT - packages_sent[i]
        if unused > most_unused:
            most_unused = unused
            most_unused_package = i + 1
    print("Package with most unused capacity:", most_unused_package, f"({most_unused} kg)")
else:
    print("No packages were sent.")
