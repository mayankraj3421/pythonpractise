# print("happy birthday",end="")
# print("helloi")
# print("happy birthday", 9,7,sep="-",end="\n")
# print("helloi")

# a=9
# b=7
# print("addition of ",a,"and",b,"is =", a+b)
# print("addition of ",a,"and",b,"is =", a-b)
# print("addition of ",a,"and",b,"is =", a*b)
# print("addition of ",a,"and",b,"is =", a/b)
# print("addition of ",a,"and",b,"is =", a//b)
# print("addition of ",a,"and",b,"is =", a**b)

# c="1"
# f="3"
# print(int(c+f))

# d=0.2
# r=9
# print(d+r)

# a=input()
# print(a)
# b=input("enter the number")
# a=input(("enter the number"))
# print(b+a)
# b=int(input("enter the number"))
# c=int(input("enter the number"))
# print(b+c)

# d="""hello my name is \"mayank
# sd\"fsdcsdsdvdsvsdv """
# print(d)

# x="mayank_raj"
# print(x[0])
# print(len(x))
# print(x[0::])
# print(x[::-1])
# print(x[-1:5:-1])

# # in negetive the end id lengthof string is -3
# print(x[0:len(x)-3:])
# print(x[-4:-2])

# STRINGS ARE IMUTABLE BUT YOU MAKE COPY

# X="Mayank"
# print(X.upper())
# print(X)
# print(X.replace("Mayank","mehul"))
# print(X)
# c="mayan is from ranchi"
# print(c.split())
# print(c.capitalize())
# print(c.count("a")) 

# i=5
# if i == True:
#     print("yes")
#     i= False
# print(i)

# x="mayank"
# print(x.find("a"))
# print(x.index("a"))

# a="m"
# print(str(a))

# import time
# ct=time.strftime('%H,%M,%S')
# print(ct)
# hour=time.strftime('%H')
# inte=int(hour)
# if(inte>=6 and inte<12):
#     print("gm")
# elif(inte>=12 and inte<=16):
#     print("good afternoon")
# else:
#     print("gn")

# a=int(input("enter the input"))
# match a:
#     case 0:
#         print(0)
    
#     case 1:
#         print(1)
#     case 2:
#         print(2)
#     case 3:
#         print(3)
#     case 4:
#         print(4)

# name="mayak"
# for i in name:
#     print(i)

# l1=["mayank ","lokhandwala","green","red"]
# for i in l1:
#     print(i)
#     for k in i:
#         print(k)

# i=6
# while(i<10):
#     print(i)
#     i=i+1

# i=int(input("enter the number"))
# while( i<=20):
#     print(i)
#     i+=1
# else:
#     print("the loop ended")

# for i in range(1,11):
   
#     if(i==5):
#         continue
#     print("5", " x ",i, " = ",5*i )
 

# for i in range(1,11):
#     if(i==5):
#         break
#     print("5", " x ",i, " = ",5*i )

# i=0
# while True:
#     print(i)
#     i+=1
#     if i==2:
#         break

# def a1vg(a,b):
#     c=(a+b)/2
#     print(c)
# a1vg(2,4)

# def l1(*a):
#     print(type(a))
#     for i in a:
#         print(i)
# l1(2,3,4,5,2,6,7,8,9,4)

# def sum(a,b):
#     print(type(a))
#     return a+b
# l=sum(2,4)
# print(l)

# list=[3,5,6,7,8,2,6,6,5,4,3,21]
# print(list[0])
# print(list[0:])
# print(list[0:-1])
# print(list[0:len(list)-1])
# list[3]=5678
# print(list)
# tuple=(3,5,6,7,8,2,6,6,5,4,3,21)
# tuple[3]=5678
# print(tuple)

l1=[2,3,5,6,5,4,2,2,6,8,7]
# l1.append("mayank")
# print(l1)

# l1.sort()
# print(l1)
# l1.sort(reverse=True)
#l1.reverse()

# print(l1.index(4))
# print(l1.count(4))


# m=l1
# print(l1)
# m[0]="mayank"
# print(l1)   #it is not advise to this becausse in pyhton it give refrence '''

# m=l1.copy()
# m[0]="sumit"
# print(m)
# print(l1)

# l1.insert(7,"krishana raj")
# print(l1)

# k=["red","greeen","vlude"]
# l1.extend(k)
# print(l1)

# c=l1+k
# print(c)
# l1=l1+k
# print(l1)

# tup=2,4,2,23,3 
# # print(tup[1:4])
# # print(tup)
# # tup=(tup[1:4])
# # print(tup)

# tp=(3,3,3,2)
# tup=tup+tp
# print(tup)  #you cannot changee tuple 
#              # directly but you can change it list or diffrent variable and can be changed 

# import time
# t=time.strftime('%H%S%M')
# hour=int(time.strftime('%H'))
# if hour >=6:
#     print("good mornig")
# elif hour >=12 and hour<=16:
#     print("good afternoon")
# else :
#     print("good night")

# country="india" 
# name="amyank"
# print(f"my name is {1} and i am from {country}")
# print(f"my name is {{1}} and i am from {{country}}")

# import this

# def docstrings(a=2,b=9):
#     '''this is program'''
#     c=a+b
#     print(docstrings.__doc__)
# docstrings()

# n=10
# i=1
# a=0
# b=1
# l1=[a,b]
# while(i<=n-2):
#    c=a+b
#    l1.append(c)
#    a=b
#    b=c
#    i+=1
# print(l1)

# factorial

# def fact(n):
#     if n==0 or n ==1:
#         return 1
#     else:
#         return n * fact(n-1)

# print(fact(n=5))

# def faboacii(a,b)
#     c=a+b

# set={2,4,2,3,2,42,3,21,1,3,3,1}
# print(set)
# print(type(set))

# s1={32,4,21,4}
# s2={56,4,2,5,2,1}
# s3={56,49,62,25,3,1}
# print(s1.union(s2,s3))
# print(s1)
# print(s1.intersection(s2))
# s1.update(s2)
# print(s1)
# s1.add("mayank")
# print(s1)
# s1.remove(5)
# print(s1)

# dict={1:"mayank",2:"mehul",3:"abhoinav"}
# # print(dict)
# # print(dict.values())
# # print(dict.keys())
# # print(dict.items())

# d1={4:"love",5:"turkmainistan"}
# dict.update(d1)
# print(dict)
# d1.clear()
# print(d1)

# print(dict)
# dict.pop(4)
# print(dict)

# dict.popitem()
# print(dict)

# class Student:
#     name="mayank"
#     grade=10
#     li=[1,6,5,8,9,6]
# std1=Student()

# print(std1.name)
# print(std1.grade)
# print(std1.li)
# print(std1) 

# class Vechicle:
#     def __init__(self,vh_num,year):
#         self.vh_num=vh_num
#         self.year=year

# car1=Vechicle("jh015634","5004")
# print(car1.vh_num)
# print(car1.year)

# car1=Vechicle("mh015634","7009")
# print(car1.vh_num)
# print(car1.year)

# class Student: #making of class
#     def __init__(self,x,y): #method
#         self.x=x 
#         self.y=y  #prooperties
#     def studentdetails(self):
#         print(f"the name of the student is {self.x}")


# std1=Student("mayank",12)  #object
# print(std1.x)
# std2=Student("mehul",9)  #object
# print(std2.x)

# std1.studentdetails()
# print(std1.__dict__)

# # modify
# print(std1.x)
# std1.x="krishna raj"
# print(std1.x)

# plymorphism

# class Student:
#     def __init__(self,name,grade,percentage,team):
#         self.name=name
#         self.grade=grade
#         self.percentage=percentage
#         self.team=team
#     def student_deails(self):
#         print(f"the name of the student  {self.name} grade  {self.grade} \
#                percentage  {self.percentage} team  {self.team+"good"}")
# team1="a"
# team2="b"

# student1=Student("mayank",'b',89,team1)
# student2=Student("mehul",'a',78,team2)

# student1.student_deails()
# student2.student_deails()

# import hellow
# hellow.goodmornig("mayank")
# hellow.goodmornig("mehul ")
# from hellow import dict
# print(dict[5])

# ecapsulation

# class Hotel:
#     def __init__(self,rooms,type):
#         self.rooms=rooms
#         self.__type=type
# hotel1=Hotel(34,"AC")
# hotel2=Hotel(12,"NON AC")
# print(hotel1.rooms,hotel1.type)
# print(hotel2.rooms,hotel2.__type)

# inheritance
class Student:
    def __init__(self,name,grade,sec):
            self.name=name
            self.grade=grade
            self.sec=sec
std1=Student("mayank",10,"A")

class Newstudent(Student):
      def __init__(self,name,grade,sec,marks):
            super().__init__(name,sec,grade)
            self.marks=marks

std2=Newstudent("mayank",4,"b","89")

# polymorfhism

class Bakery:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        
     