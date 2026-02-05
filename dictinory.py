#dictionary collecion of keys : value pairs
dict1 = {"emplayID":20426503, "emp_name":"saikumar",
          "emp_last_name":"sura" ,"emp_age":26}
print(dict1["emplayID"])      # we use [] to check key values
print(dict1["emp_last_name"])

# compatibility - for keys we can use only tuple,floats,integers,stings ex1
#                 for values we can use any tipe of python. ex2

dict2 = {(1,2,3):"one-two-three", 1.0:"one point zero", 1:"one", "four":4} #ex1
dict3 = {1:{1,2,3,}, 2:(1,2,3), 3:[1,2,3], 4:"four", 5:5, 6:6.0, 7:True }   #ex2
print(dict3[3][0]) #result = 1 (by nested indexing)

# Nested dictionry in a dictinory
emply1 = {"name":"sai kumar",
           "last name":"sura",
             "mobile num":"8500035791",
             "address":{"ho-no":"5-61",
                        "village":"Narauanpur",
                        "pin_code":"505303"
                        }
                        
        }
print(emply1["address"]["village"])

# Find "treasure" from v
v = {1:[1,2,3], 2:(1,2,3,[1,2,3,4,{1:"Hello",2:"Treadure"}])}
print(v[2][3][4][2])

######## Fuctions: Add , Remove ,Change items #####
dict4 = {"name":"sai", "em_id":20496503, "Adrs":"nrp" }
#to update value
dict4["name"]="saikumar"
print(dict4)
# adding pair of key and values
dict4["last_name"]= "sura"
print(dict4)
# to add multiple pairs
dict4.update({"age":"26", "gende":"m"})
print(dict4)
# to remove pop 
dict4.pop("Adrs")
print(dict4)