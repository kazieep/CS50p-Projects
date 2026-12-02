greeting=input("greeting: ").strip( ).lower( )
hello=greeting.startswith("hello")
h= greeting.startswith("h")

if hello:
    print("$0")

elif h:
    print("$20")

else:
    print("$100")
    

