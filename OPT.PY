import random
username = input("Enter username:")
password = input("Enter password:")
generated_otp = random.randint(1111,9999)
print(f"Generated OTP:{generated_otp}")
entered_otp = int(input{"please enter OTP:"})
master_username = "Admin"
master_password = "Admin@123"
if(username == master_username and password == master_password and generated_otp == entered_otp):
   print("Login success")
else:
   print("please check username/password/otp")
