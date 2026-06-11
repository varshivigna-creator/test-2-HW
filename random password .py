import random
print("===random password generator===")
lentgh=int(input("enter password length:"))

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"

pasword=" "
for i in range(lentgh):
      random_char=random.choice (characters)
      password = pasword + random_char

print("Generated Password:", password)


