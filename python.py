import string,random
size=int(input("Enter your digit do you want in your password : "))
mylist=string.digits+string.punctuation+string.ascii_letters
mylist=list(mylist)
shuffle4mylist=list.copy(mylist)
random.shuffle(shuffle4mylist)
password=[]
for x in range(0,size):
    element=shuffle4mylist[x]
    password.append(element)

for x in password:
    print(x,end="")
