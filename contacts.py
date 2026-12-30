ph = {"num1" : 1290, "num2": 1233, "num3" : 1344}
print(ph["num1"])
ph["num4"] = 1455
ph["num2"] = 1556
del ph["num3"]
for k,v in ph.items():
    print(k,v)
phone = ph.get("num3", "Error: Sorry, Requested Object hasn't been found")
print(phone)