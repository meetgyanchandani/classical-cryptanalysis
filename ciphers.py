def caesar(text, shift):                                    #Defining the caesar function
    loweralphabets = 'abcdefghijklmnopqrstuvwxyz'
    capitalalphabets = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    caesar_text1 = ''
    for i in text:
        if i in capitalalphabets:
            caesar_text1 += chr(65 + (ord(i) - 65 + shift) % 26)  #65+(ord(i)-65+shift) calculates the shift as ord('A') is 65
        elif i in loweralphabets:
            caesar_text1 += chr(97 + (ord(i) - 97 + shift) % 26)  #97+(ord(i)-97+shift) calculates the shift as ord('a') is 97
        else:
            caesar_text1 += i
    return caesar_text1                                     #returns the encoded text


def vigenere(text, key, decrypt=False):                     #defining the vigenere function
    n = len(key)
    encryptedtext = ''
    decryptedtext = ''
    shift = []
    l = 0
    for i in key.upper():                                   #calculating shift for each letter in key as a list
        shift += [ord(i) - ord('A')]
    i = 0
    if not decrypt:
        while len(encryptedtext) <= len(text) and i < n and l < len(text):  #we need encryptedtext length = original length and i should be less than n for index to be in shift list and l will be less than len(text) to ensure all elements are iterated of text
            if text[l].upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                encryptedtext += caesar(text[l], shift[i])  #doing shift and adding if text at l index upper() is in capital alphabets and calculating shifts
                i += 1                                      #incrementing i so next shift value is used for next iteration
            else:
                encryptedtext += text[l]                    #if text element at index l upper() is not a capital letter adding it as it is like space and punctuations
            l += 1
            if i >= n:                                      #if i exceeds shift length list then setting i back to 0 to start from shift for first key letter again
                i = 0
        return encryptedtext                                #returning encrypted text
    if decrypt:
        while len(decryptedtext) <= len(text) and i < n and l < len(text):  #decrypt part uses same logic we just do negative shift for that corresponding shift as -1*shift[i]
            if text[l].upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                decryptedtext += caesar(text[l], (-1 * shift[i]))
                i += 1
            else:
                decryptedtext += text[l]
            l += 1
            if i >= n:
                i = 0
        return decryptedtext