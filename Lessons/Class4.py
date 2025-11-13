# ===========================FOR LOOP===================================
import sys

for i in range(0, 10, 2): #start, stop, step
    print(f"Loop iteration: {i}")

print()

for i in range(10,-1,-1):
    if i == 5:
        continue
    print(f"Loop iteration: {i}")


#======== Arguments for terminal ================
print(sys.argv[0])
print(sys.argv[1])
print(sys.argv[2])

