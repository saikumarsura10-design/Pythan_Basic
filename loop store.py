#while loop to store in list2
list1 = ["ant","roaches","bugs","cat"]
index = 0
list2 = []
while index < len(list1):
    list2.append(list1[index].upper())
    index+=1
print(list2)

#for loop to store in list4
list3 = ["apple",'banana',"mango"]
list4 =[]
for i in list3:
    list4.append(i.upper())
print(list4)

#nested for loop 
list5 = [[1,2,3],[4,5,6],[7,8,9]]
list6 =[]
for i in list5:
    for x in i:
        list6.append(x**2)
print(list6)