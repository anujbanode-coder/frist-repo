#indexing 
numbers=[10,20,30,40,50]
print("first element ",numbers[0])
print("last element ",numbers[-1])

print("=" * 60) 

#slicing
numbers=[36,48,60,72,84]
print(numbers[1:4])
print(numbers[:3]) 

print("=" * 60)

#appenl/insert/remove/pop
numbers=[12,24,36,48,50]
numbers.append(60)
print("after append:", numbers)    
numbers.insert(1,15)
numbers.remove(36)
numbers.pop()
print("the numbers:", numbers)

print("=" * 60)

#sort/sorted
numbers=[9,3,6,1,5]
numbers.sort()
print("sorted :", numbers)

print("=" * 60)

#reverse
numbers=[55,44,33,22,11]
numbers.reverse()
print(numbers)

print("=" * 60)

#min/max/sum
numbers=[5,10,15,20,25]
print("min:", min(numbers))
print("max:", max(numbers))
print("sum:", sum(numbers)) 

print("=" * 60)