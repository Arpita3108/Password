import sys
script_name =(sys.argv[0])

if len(sys.argv[0]) ==2:
    password =int(map(sys.argv[0]))
    print("Using command line inputs")
else:
    print("No input given using default values")

#Default values
    password = 3456

#Confirming the password
    if password == 3456:
        print("Match-Confirm password")
    elif password != 3456:
        print("Mismatch,try again")
    else:
        print("Reset password")

#Display result
print("password=",password)