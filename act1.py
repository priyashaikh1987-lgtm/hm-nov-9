num = int(input("Enter a number: "))
while num >= 1:
    num1 = num 
    print("there are", num1 , "ones in",num)
    break
while num >= 10:
    num10 = num // 10
    print("There are", num10, "tens in", num)
    break
while num >= 100:
    num100 = num // 100
    print("There are", num100, "hundreds in", num)
    break
while num >= 1000:
    num1000 = num // 1000
    print("There are", num1000, "thousands in", num)
    break
while num >= 10000:
    numtt = num // 10000
    print("There are", numtt, "ten thousands in", num)
    break
while num >= 100000:
    numht = num // 100000
    print("There are", numht, "hundred thousands in", num)
    break
while num >= 1000000:
    numm = num // 1000000
    print("There are", numm, "millions in", num)
    break