#step,start, 
x = "123456789"
print(x[5:2:-1])

#replace function to reolace any sring
str1 = "Hello world"
str2 = str1.replace("Hello","hi")
str3 = " Enter"
y = f"{str2}{str3}"
print("hi" in y) # in function to check any value prasent in string

#partitiomn to separate wanted string from given string it ha 3 parts 
url = "https:google.com"
print(url.partition("google.com")) 
 
 #split it splits by given charecter
s = "I want you to figure out how many charecters in this sentence."
a = s.split(" ")
print(a)

#strip and replace strip removes the give charecters \ replace replaces the given string
b = "   ##***saikumar## sura***## "
w = b.strip("#* ").replace("#","")
print(w)

#title to convert in to title
book_title = "to kill a mocking brid"
z = book_title.title()
print(z)

#format strings() # same sa f steings 
D1 = 20
D2 = 15
Day = "D1 {},D2 {}".format(D1,D2)
print(Day)
