def main():
    Answer = input("What is the answer to the Great Question of Life, the Universe and Everything? ").strip( ).lower( )
    
    if Answer=="42" or Answer=="forty two" or Answer=="forty-two":
        print("yes")
    
    else:
        print("no")

main()