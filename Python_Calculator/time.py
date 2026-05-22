time = int(input("Enter current hour (0-23): "))

if time < 12:
    print("Good Morning!")
elif time < 17:
    print("Good Afternoon!")
elif time < 21:
    print("Good Evening!")
else:
    print("Good Night!")