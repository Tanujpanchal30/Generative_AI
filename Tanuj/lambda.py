mul = lambda x,y : x * y
print(mul(3,5))



def total(*numbers):
    return sum(numbers)
print(total(1,2,3,4,5,6))

even_odd = [x % 2 == 0 for x in range(10)]
print(even_odd)
