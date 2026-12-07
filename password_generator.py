def FormChecker():

    while True:

        numbers = input("Enter a number:  ")
        if numbers.isdigit() and len(numbers)>= 4:
            print("Correct,it is a number")
            break
        else:
            print("Error: enter at least 4 numbers")
    while True:
            letters = input("Enter a letter:  ")
            if letters.isalpha() and len(letters)>= 4:
                print("Correct, it is a letter")
                break
            else:
                print("Error: enter at least 4 letters")

    while True:    
                symbols=input("Enter a symbols (+, -, @): ")
                if not symbols.isalnum() and len(symbols)>= 2:
                    print("Correct,it is a symbol")
                    break
                else:
                    print("Error: enter at least 2 symbols")

    password = letters + numbers + symbols
    print("Your password is:", password)
FormChecker()
