#1 tuple creation
data=("rahul", 25,"nagpur")
print(data)
print(data[0])


#tuple indexing
person=("john", 30, "new york")
name,age,city=person
print(name)
print(age)
print(city)


#name tuple
student=.namedtuple("Student", ["name", "age"])
s1=student("rahul", 20, "A")
print(s1.name)
print(s1.age)   


#SET creation 
numbers={1,2,3,3,4,4,5,6,7}
print(numbers)#duplicate remove


#set operations
A={1,2,3,4}
B={3,4,5,}
print("union:", A | B)
print("intersection:", A & B)
print("difference:", A - B)

#frozenset
fs=frozenset([1,2,3,4])
print(fs)


#set membership
numbers={10,20,30}
print(20 in numbers)