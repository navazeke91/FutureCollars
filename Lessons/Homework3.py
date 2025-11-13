CAPACITY = 20

max_items = int(input("Enter the maximum number of items: "))

current_weight = 0
packages_sent = 0
unused_list = []
items_entered = 0
package_number = 1

while items_entered < max_items:
    try:
        item_weight = int(input("Enter item weight (1-10) or 0 to finish: "))
    except:
        print("Invalid input")
        continue

    if item_weight == 0:
        break
    if item_weight < 1 or item_weight > 10:
        print("Weight must be between 1 and 10")
        continue

    if current_weight + item_weight > CAPACITY:
        unused_list.append((package_number, CAPACITY - current_weight))
        packages_sent += 1
        package_number += 1
        current_weight = item_weight
    else:
        current_weight += item_weight

    items_entered += 1

if current_weight > 0:
    unused_list.append((package_number, CAPACITY - current_weight))
    packages_sent += 1

total_weight = 0
for pkg_num, unused in unused_list:
    total_weight += CAPACITY - unused

total_unused = packages_sent * CAPACITY - total_weight

worst_pkg_num = 0
worst_unused = -1
for pkg_num, unused in unused_list:
    if unused > worst_unused:
        worst_unused = unused
        worst_pkg_num = pkg_num

print("Number of packages sent:", packages_sent)
print("Total weight:", total_weight)
print("Total unused capacity:", total_unused)
print("Package with most unused capacity:", worst_pkg_num, "with", worst_unused, "kg")
