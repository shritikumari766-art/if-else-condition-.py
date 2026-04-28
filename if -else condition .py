#1 Positive / Negative
num=int(input("enter your number :"))
if num>0:
    print("number is positive")
else:
    print("number is negative")


#2 Voting eligibility
age=int(input("enter your age "))
if age>=18:
    print("eligible to vote")
else:
    print("not eligible")


#3 Divisible by 7
num=int(input("enter your number:"))
if num%7==0:
    print("divisible by 7")
else:
    print("not divisible")


#4 Pass
marks=int(input())
if marks>40:
    print("pass")
else:
    print("fail")


#5 Greater than 100
num=int(input())
if num>100:
    print("greater than 100")
else:
    print("less than 100")


#6 Temperature
temp=int(input())
if temp>45:
    print("too high")
else:
    print("normal")


#7 String length
string=input()
if len(string)>8:
    print("too long")
else:
    print("ok")


#8 Password
password=input()
if password=="admin123":
    print("login")
else:
    print("wrong")


#9 Multiple of 10
num=int(input())
if num%10==0:
    print("yes")
else:
    print("no")


#10 Balance
balance=float(input())
if balance<1000:
    print("low balance")
else:
    print("ok")


#11 Even/Odd
num=int(input())
if num%2==0:
    print("even")
else:
    print("odd")


#12 Largest of two
a=int(input())
b=int(input())
if a>b:
    print("a greater")
else:
    print("b greater")


#13 Driving license
age=int(input())
if age>=18:
    print("eligible")
else:
    print("not eligible")


#14 Pass 60
marks=int(input())
if marks>=60:
    print("pass")
else:
    print("fail")


#15 Positive
num=int(input())
if num>0:
    print("positive")
else:
    print("negative")


#16 Vowel
char=input()
if char.lower() in ['a','e','i','o','u']:
    print("vowel")
else:
    print("consonant")


#17 Leap year
year=int(input())
if year%4==0:
    print("leap")
else:
    print("not leap")


#18 Salary
salary=int(input())
if salary>50000:
    print("taxable")
else:
    print("not taxable")


#19 >50
num=int(input())
if num>50:
    print("yes")
else:
    print("no")


#20 Largest of three
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print("a largest")
elif b>c:
    print("b largest")
else:
    print("c largest")


#21 Positive/Negative/Zero
num=int(input())
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")


#22 Grade
marks=int(input())
if marks>=90:
    print("A")
elif marks>=75:
    print("B")
elif marks>=60:
    print("C")
else:
    print("fail")


#23 Triangle
s1=float(input())
s2=float(input())
s3=float(input())
if s1==s2==s3:
    print("equilateral")
elif s1==s2 or s2==s3 or s1==s3:
    print("isosceles")
else:
    print("scalene")


#24 Character type
ch=input()
if ch.isupper():
    print("uppercase")
elif ch.islower():
    print("lowercase")
elif ch.isdigit():
    print("digit")
else:
    print("special")


#25 Electricity bill
units=int(input())
if units<=100:
    bill=units*0.5
elif units<=200:
    bill=100*0.5+(units-100)*0.75
elif units<=300:
    bill=100*0.5+100*0.75+(units-200)*1.2
else:
    bill=100*0.5+100*0.75+100*1.2+(units-300)*1.5
print(bill)


#26 Login
username=input()
password=input()
if username=="admin" and password=="admin123":
    print("success")
else:
    print("fail")


#27 3 subjects pass
a=int(input())
b=int(input())
c=int(input())
if a>=40 and b>=40 and c>=40:
    print("pass")
else:
    print("fail")


#28 Second largest (2 numbers)
a=int(input())
b=int(input())
if a>b:
    print(b)
else:
    print(a)


#29 Loan eligibility
age=int(input())
salary=int(input())
credit=int(input())
if age>25 and salary>=250000 and credit>=700:
    print("eligible")
else:
    print("not eligible")


#30 Day name
day=int(input())
if day==1:
    print("monday")
elif day==2:
    print("tuesday")
elif day==3:
    print("wednesday")
elif day==4:
    print("thursday")
elif day==5:
    print("friday")
elif day==6:
    print("saturday")
elif day==7:
    print("sunday")
else:
    print("invalid")


#31 Month
m=int(input())
if m==1:
    print("january")
elif m==2:
    print("february")
elif m==3:
    print("march")
elif m==4:
    print("april")
elif m==5:
    print("may")
elif m==6:
    print("june")
elif m==7:
    print("july")
elif m==8:
    print("august")
elif m==9:
    print("september")
elif m==10:
    print("october")
elif m==11:
    print("november")
elif m==12:
    print("december")
else:
    print("invalid")


#32 Grade %
p=int(input())
if p>=90:
    print("A+")
elif p>=80:
    print("A")
elif p>=70:
    print("B")
elif p>=60:
    print("C")
elif p>=50:
    print("D")
else:
    print("F")


#33 Bonus
t=int(input())
if t>=10:
    print("20%")
elif t>=5:
    print("10%")
elif t>=2:
    print("5%")
else:
    print("0%")


#34 Traffic signal
a=int(input())
if a==1:
    print("stop")
elif a==2:
    print("ready")
elif a==3:
    print("go")
else:
    print("invalid")


#35 Temperature type
a=int(input())
if a<15:
    print("cold")
elif a<25:
    print("warm")
else:
    print("hot")


#36 Employee category
a=int(input())
if a<30000:
    print("junior")
elif a<60000:
    print("mid")
else:
    print("senior")


#37 Discount
a=int(input())
if a>20000:
    print("15%")
elif a>15000:
    print("10%")
else:
    print("no discount")


#38 Digit type
a=int(input())
if 0<=a<10:
    print("single")
elif a<100:
    print("double")
else:
    print("multi")


#39 Performance
p=int(input())
if p<30:
    print("poor")
elif p<75:
    print("average")
elif p<90:
    print("good")
else:
    print("excellent")


#40 Divisible by 5 and 11
h=int(input())
if h%5==0 and h%11==0:
    print("yes")
else:
    print("no")


#41 Login again
username=input()
password=input()
if username=="admin" and password=="admin123":
    print("success")
else:
    print("fail")


#42 Pass with avg
m1=int(input())
m2=int(input())
m3=int(input())
avg=(m1+m2+m3)/3
if m1>=40 and m2>=40 and m3>=40 and avg>=50:
    print("pass")
else:
    print("fail")


#43 Between 10-100
num=int(input())
if num>10 and num<100:
    print("yes")
else:
    print("no")


#44 Exam eligibility
att=int(input())
med=input().lower()
if att>=75 or med=="yes":
    print("eligible")
else:
    print("not")


#45 Valid day
day=int(input())
if 1<=day<=31:
    print("valid")
else:
    print("invalid")


#46 Email
email=input()
if "@" in email and "." in email:
    print("valid")
else:
    print("invalid")


#47 Insurance
age=int(input())
health=input().lower()
income=int(input())
if age>=18 and health=="good" and income>=30000:
    print("eligible")
else:
    print("not")


#48 Leap full
year=int(input())
if (year%4==0 and year%100!=0) or (year%400==0):
    print("leap")
else:
    print("not")


#49 Tax simple
income=int(input())
if income<=250000:
    tax=0
elif income<=500000:
    tax=income*0.05
else:
    tax=income*0.1
print(tax)


#50 Promotion
exp=int(input())
score=int(input())
if exp>=5 and score>=80:
    print("yes")
else:
    print("no")


#51 Strong password
password=input()
if len(password)>=8 and any(ch.isdigit() for ch in password):
    print("strong")
else:
    print("weak")


#52 Delivery
amount=int(input())
location=input().lower()
if location=="local" and amount>500:
    print("free")
else:
    print("charge")


#53 Qualified
score=int(input())
if score>=50:
    print("yes")
else:
    print("no")


#54 Movie ticket
age=int(input())
time=input().lower()
if age<21 and time=="day":
    print("10")
elif age<21 and time=="night":
    print("12")
else:
    print("15")


#55 Bank account
balance=int(input())
if balance<1000:
    print("basic")
elif balance<50000:
    print("saving")
else:
    print("premium")


#56 Calculator
print("1 2 3 4")
c=int(input())
a=int(input())
b=int(input())
if c==1:
    print(a+b)
elif c==2:
    print(a-b)
elif c==3:
    print(a*b)
elif c==4:
    if b!=0:
        print(a/b)
    else:
        print("error")
else:
    print("invalid")


#57 Student result
a=int(input())
b=int(input())
c=int(input())
if a>=40 and b>=40 and c>=40:
    print("pass")
else:
    print("fail")


#58 Second largest (3 numbers)
a=int(input())
b=int(input())
c=int(input())
nums=[a,b,c]
nums.sort()
print(nums[1])


#59 Salary check
s=int(input())
if s>50000:
    print("taxable")
else:
    print("not")


#60 Menu
print("1 add 2 sub 3 mul 4 div")
ch=int(input())
a=int(input())
b=int(input())
if ch==1:
    print(a+b)
elif ch==2:
    print(a-b)
elif ch==3:
    print(a*b)
elif ch==4:
    if b!=0:
        print(a/b)
    else:
        print("error")
else:
    print("invalid")