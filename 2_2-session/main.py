# broken_laptop = ["Dell-XPS-900", "MacBook-2015"]
broken_laptop = ["Dell-XPS"]
office_inventory = ["Lenovo-T480", "Dell-XPS-900", "HP-Pavilion", "Macbook-M1"]

if broken_laptop in office_inventory:
    print(f"{broken_laptop} is not broken")
# elif broken_laptop in office_inventory:
#     print (f"{broken_laptop}this laptop is not broken")
else :
    print(f"{broken_laptop} is broken")
