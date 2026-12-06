alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]


def encodedText(message, shifter_number):
    chiper_text = ""
    for letter in message:
        letterIndex = alphabet.index(letter) + shifter_number
        letterIndex %= len(alphabet)
        shifted_letter = alphabet[letterIndex]
        chiper_text += shifted_letter
            
    print(f"Your encoded text is: {chiper_text}\n")


def decodedText(message, shifter_number):
    chiper_text = ""
    for letter in message:
        letterIndex = alphabet.index(letter) - shifter_number
        letterIndex %= len(alphabet)
        shifted_letter = alphabet[letterIndex]
        chiper_text += shifted_letter

    print(f"Your decoded text is: {chiper_text}\n")



def mainChiperFunc(choice, message, shifter_number):
    
    if choice == "encode":
        encodedText(message, shifter_number)
    else:
        decodedText(message, shifter_number)
   

while True:
    choice = input("Type 'encode' for encrypt or type 'decode' for decrypt: \n")
    message = input("Enter your message: \n")
    shifter_number = int(input("How many letter you wanted to shifted: \n"))
    mainChiperFunc(choice, message, shifter_number )
    next_choice_option = input("Are you want to do again? If yes type 'yes' or if no type 'no': \n")
    if next_choice_option == "yes":
        continue
    else:
        break



    
    


        















