import random


def pick_term():
    while True:
        choice = input('Enter terms (m)anually or from (d)ocument? ')
        num = int(input('How many words would you like? '))

        if choice in ['m', 'manual', 'manually']:
            res = []
            manual_list = input("Enter list of term: ")

            for _ in range(num):
                res.append(random.choice(manual_list))
            for word in res:
                print(word)

        elif choice in ['d', 'document']:
            path = input('Enter path to document: ')
            try:
                # Attempt to open the file in read mode ('r')
                with open(path, "r") as file:
                    arr = []
                    res = []
                    content = file.read()  # Read the entire content of the file
                    word = ''
                    for letter in content:
                        if letter not in ['\n', '\t', ' ']:
                            word += letter
                        else:
                            arr.append(word)
                            word = ''

                    for _ in range(num):
                        print(random.choice(arr))
                    for word in res:
                        print(word)

            except FileNotFoundError:
                # Handle the specific error if the file does not exist
                print("Error: The file was not found.")
            except IOError as e:
                # Handle other input/output errors, such as permission issues
                print(f"Error reading file: {e}")
            except Exception as e:
                # Catch any other unexpected exceptions
                print(f"An unexpected error occurred: {e}")

        again = input('Select again (y/n)? ')
        if again not in ['y', 'yes']:
            print('bye~!')
            return


pick_term()
