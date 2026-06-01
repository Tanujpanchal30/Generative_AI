t = (23, 45, 34, 879, 657, 45)

maximum = t[0]
minimum = t[0]

for i in t:
    if i > maximum:
        maximum = i
    
    if i < minimum:
        minimum = i

print("Maximum:", maximum)
print("Minimum:", minimum)


# print(max(t))
# print(min(t))
