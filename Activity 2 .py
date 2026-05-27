def power4(number):

    count = 0

    if(number&(~(number&(number - 1)))):

        while(number > 1):
            number >>= 1
            count += 1

        if(count % 2 == 0):
            return True
        else:
            return False

number = int(input("Enter your number"))
if(power4(number)):
    print("\nNumber is power of 4")
else:
    print("\nNumber is not power of 4")

        
