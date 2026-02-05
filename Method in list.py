# Nested indexing
list1 = [[1,2,3,4],["a","b","c"],
         [1.2,1.3,1.4]]
print(list1[2][-2])
 #### METHODS IN LIST ####
 #append
list2 = ["hi","hello","bye","good night"]
list2.append("good evening")
print(list2)
 
 #extend
list2.extend(["good mornind","good afternoon"])
print(list2)

#insert 
list2.insert(0,"well come")
print(list2)

#pop elementd             #it can remove and can help to store in variable
list2.pop(0)
Out_of_list = list2.pop(0)
print(list2)
print(Out_of_list)

#remove from list              ##cant save in other variables liske pop
list2.remove("bye")
print(list2)

#clear                      ###not like deleting it empty the list
list2.clear()
print(list2)

#rever
list3 = ["sai","kumar","sura"]
updated_l3 = list3[::-1]
print(updated_l3)
# TO chamge parmanent using method @reverseing
list3.reverse
print(list3)

#sorting assending desenfing order
list4 = [4,3,6,5,2,7,9,1,8]
upd_l4 = sorted(list4,reverse= True) #updating storing in to onether variable
print(upd_l4)
list4.sort() #permanent change on given list
print(list4,)

# ALL & ANY


#count in list
list5 = [3,3,5,3,5,7,6,3,6,8,9,2,4,6,7,8,8,]
print(list5.count(3))
print(list5.index(8))