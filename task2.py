name = input("Enter Passenger Name:")
dist = float(input("Enter Distance (km):"))
v_type = int(input("Enter Vehicle Type (1 for Bike, 2 for Car, 3 for Bus):"))
vlist =["","Bike","Car","Bus"]

if dist <=50:
    if v_type ==1:
        rate =5
    elif v_type ==2:
        rate =10
    elif v_type ==3:
        rate =8

elif dist <=200:
    if v_type ==1:
        rate =4
    elif v_type ==2:
        rate =9
    elif v_type ==3:
        rate =7

else:
    if v_type ==1:
        rate =3.5
    elif v_type ==2:
        rate =8
    elif v_type ==3:
        rate =6

cost = rate *dist
if cost >=1500:
    disc =0.05
else:
    disc =0
t_cost =cost - cost*disc

print("Passenger Name :",name)
print("Vehicle Type:",vlist[v_type])
print("Distance :",dist)
print("Base Fare:",cost)
print(f"Discount ({disc*100}%) : {cost*disc}")
print("Total Amount Payable :",t_cost)
if dist >500:
    print("“It's better to travel by train or flight for long distances.”")


