#### sets are unordered collection of items ## set operations
set1 = {1,2,3}
set2 = {3,2,1}
set1 == set2 

set3 = {1,2,3,4,5}
set4 = {4,5,6,7,8}
#union
set_uni = (f"union={set3.union(set4)}")
#intersection
set_inter = (f"intersection={set3.intersection(set4)}")
#difference
set_diff = (f"difference={set3.difference(set4)}")
#symmetric_difference
ser_sym = (f"symmetric_difference={set3.symmetric_difference(set4)}")
#result
print(set_uni)
print(set_inter)
print(set_diff)
print(ser_sym)

#add
set5 = {"car","ball,moon"}
set5.add("sun")            #to add 1 itam
#update
set5.update("kind","qeen")           #to add multiple itoms at a time
#remove
set5.remove("ball") #to remove intems
#discard
set.discard("car")  #to remove intems is are not having wont get error