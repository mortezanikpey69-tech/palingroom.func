def palin(a):
    b=a[::-1]
    print(b)
    if a==b:
        print("palingroom ")
    else:
        print( "not palingroom")

while True:
    m=input("enter one string: " )
   
    palin(m)