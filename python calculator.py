
         
ask="y"       
while ask=="y":
    n1=int(input("enter first number"))
    n2=int(input("enter second number"))
    op=input ("enter an operation(+ - / *):")
    
    match op:
        case "+":
            print(n1+n2)
        
        case "-":
            print(n1-n2)
            
        case "/":
            if n2==0:
               print("cannot divide by zero")
            else:   
               print(n1/n2)
            
        case "*":
            print(n1*n2)
        case _:
            print("error") 
    ask=input("do you want to continue?(y/n)")     
         


    
