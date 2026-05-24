def calculator():
    while True:
        print("python calculator")
        print("1.add \n2.mult\n3.div\n4.sub\n5.exit")
        op = input("enter the respective number of the operation you want:")
        if op == "5":
            break
        if op in ["1","2","3","4"]:
            try:
                n1 = float(input("enter first number:"))
                n2 = float(input("enter second number:"))
                if op == "1":
                    print(n1+n2)
                elif op == "2":
                    print(n1*n2)
                elif op == "3":
                    if n2 == 0:
                        print("not defined")
                    else:
                        print(n1/n2)
                    
                elif op =="4":
                    print(n1-n2)
            except ValueError:
                print("invalid input")
        else:
            print("invalid input enter a number (1-5)")
while True:
    calculator()
