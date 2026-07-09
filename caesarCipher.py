alphabet=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
numbers=['0','1','2','3','4','5','6','7','8','9']


def caesar(message, shiftNumber,operation):
    """Encrypt or decrypt a message shifting the characters a certain number of positions."""

    outputMessage=""
    encodeOrDecode="encoded"
    if operation ==1 : 
        shiftNumber*=-1 # Decode the message
        encodeOrDecode="decoded"
    for char in message:
        if char ==" ":
            outputMessage+=" "
        
        elif char in alphabet:
            indexShifted= (alphabet.index(char)+shiftNumber)%26
            outputMessage+=alphabet[indexShifted]
        
        elif char in numbers:
            indexShifted=(numbers.index(char)+shiftNumber)%10
            outputMessage+=numbers[indexShifted]
        else:
            outputMessage+=char # Any other Symbol or character.

    print(f"Here's the {encodeOrDecode} result: {outputMessage}")    


