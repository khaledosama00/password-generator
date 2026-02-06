
import random 

print("--------------------")
print("-----------welcome to password generator---------")
print("---------------------------")

a = int(input("How many characters do you want for the password?(4 at least): "))
b = int(input("1-How many capital letters? you want :"))
c = int(input("2-How many letters is small you want : "))
d = int(input("3-How many numbers? you want : "))
f = int(input("4-How Many symbols? you want :"))

if a == (b + c + d + f):
        password = []

        B = random.choices(string.ascii_uppercase, k=b)
        password += B

        C = random.choices(string.ascii_lowercase, k=c)
        password += C

        D = random.choices(string.digits, k=d)
        password += D

        F = random.choices(string.punctuation, k=f)
        password += F

        random.shuffle(password)
        result = "".join(password)
        print("password is :", result)
else:
        print("wrong, Enter the correct equation")
#البرنامج بيخلّي المستخدم يحدد 
# طول الباسورد وعدد الحروف الكبيرة والصغيرة والأرقام والرموز، ويتأكد إن مجموعهم صح.
#بعد كده يولّد باسورد عشوائي بالمواصفات دي، يخلّط الحروف، ويطبع النتيجة.