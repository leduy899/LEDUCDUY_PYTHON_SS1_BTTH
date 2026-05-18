# 1.Nhap thong tin benh nhan v ep kieu
name = input("Nhap ten benh nhan: ")
gender = input("Nhap gioi tinh: ")
date_of_birth = int(input("Nhap nam sinh: "))
phone_number = input("Nhap vao so dien thoai: ")
email = input("Nhap vao email: ")
intital_symptoms = input("Nhap trieu chung ban dau: ")
examination_costs=float(input("Nhap chi phi kham: "))

# Tao ma benh nhan tu dong
import random
random_number =random.randint(100,999)
# Randint de lay ngau nhien so nguyen
id = f'BN{date_of_birth}{random_number}'

# Hien thi thong tin benh nhan
print("\n-----The benh nhan-------")
print(f'Ma BN        :{id,type(id)}')
print(f'Ten          :{name,type(name)}')
print(f'Gioi tinh    :{gender,type(gender)}')
print(f'Nam sinh:    :{date_of_birth,type(date_of_birth)}')
print(f'Email        :{email,type(email)}')
print(f'Trieu chung  :{intital_symptoms,type(intital_symptoms)}')
print(f'Chi phi      :{examination_costs,type(examination_costs)}')