while True:
    p1 = float(input("Enter the first number: "))

    while True:
        znak = input("Enter the symbol: ")
        p2 = float(input("Enter the next number: "))
    
        if znak is "+":
            p1 = p1 + p2
        elif znak is "-":
            p1 = p1 - p2
        elif znak is "*":           
            p1 = p1 * p2
        elif znak is "/":
            if p2 == float(0):
                print("Division by zero")
                continue
            else:
                p1 = p1 / p2
        
        print("Result: " + str(p1))
