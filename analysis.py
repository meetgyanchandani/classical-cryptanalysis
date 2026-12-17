from ciphers import caesar, vigenere

ENGLISH = {
    'A': 8.2, 'B': 1.5, 'C': 2.8, 'D': 4.3, 'E': 12.7, 'F': 2.2,
    'G': 2.0, 'H': 6.1, 'I': 7.0, 'J': 0.15, 'K': 0.77, 'L': 4.0,
    'M': 2.4, 'N': 6.7, 'O': 7.5, 'P': 1.9, 'Q': 0.095, 'R': 6.0,
    'S': 6.3, 'T': 9.1, 'U': 2.8, 'V': 0.98, 'W': 2.4, 'X': 0.15,
    'Y': 2.0, 'Z': 0.074
}  #ENGLISH FREQUENCY DICTIONARY

ALPHABETS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def letter_freq(text):
    d = {}
    n = 0
    for i in text:
        if i.upper() in ALPHABETS:
            n += 1                                          #calculating length without spaces and punctuation
    for i in text:
        if i.upper() in d and i.upper() in ALPHABETS:       #counting occurrence of letters
            d[i.upper()] += 1
        elif i.upper() not in d and i.upper() in ALPHABETS:
            d[i.upper()] = 1
    for i in ALPHABETS:
        if i not in d:
            d[i] = 0                                        #setting frequency 0 for letters that dont appear
        else:
            d[i] = (d[i] / n) * 100 if n > 0 else 0         #calculating frequency for letters that appear
    return d


def chi_squared_list(ciphertext):                           #finding list xisquare for plotting using same above code
    xi_squared = []
    for i in range(0, 26):                                  #testing every shift possible from 0 to 25
        d = {}
        xisquare = 0
        text = caesar(ciphertext, i)
        n = 0
        for ch in text:
            if ch.upper() in ALPHABETS:                     #counting number of letters by filtering out space and punctuation marks
                n += 1
        for ch in text:
            if ch.upper() in d and ch.upper() in ALPHABETS: #counting occurrence of each letter and storing it as key value pair
                d[ch.upper()] += 1
            elif ch.upper() not in d and ch.upper() in ALPHABETS:
                d[ch.upper()] = 1
        for j in ALPHABETS:                                 #now for every letter in alphabets we calculate xisquare
            e = n * (ENGLISH[j] / 100)                      #frequency for letter in text using standard alphabet frequency (divided by 100 to convert %)
            if j in d:
                o = d[j]                                    #occurrence of that alphabet
                xisquare += ((o - e) ** 2) / e              #calculating xisquare
            else:
                xisquare += e                               #if occurrence=0 from formula xisquare is expected frequency for that letter
        xi_squared += [xisquare]                            #appending xisquare value in a list for all shifts
    return xi_squared


def break_caesar(ciphertext):                               #Defining the break_caesar function to decode
    xi_squared = chi_squared_list(ciphertext)
    for i in range(0, 26):
        if xi_squared[i] == min(xi_squared):                #finding index for minimum xisquare
            winningshift = i                                #finding winning shift from the index
    return (winningshift, caesar(ciphertext, winningshift), xi_squared)


def ic_list(text, max_len=20):                              #defining function to determine ic list for plotting
    iclist = []
    for s in range(1, max_len + 1):                         #checking for key length 1 to 20 to find winning key length
        filteredtext = ''
        for o in text:
            if o.upper() in ALPHABETS:
                filteredtext += o.upper()
        columns = []
        for j in range(s):                                  #dividing text in same number of columns as key length
            columns += [filteredtext[j::s]]                 #storing all columns in a list
        total_ic = 0
        for k in columns:                                   #iterating in each column (fixed: outside j loop)
            n = 0
            d = {}
            for i in k:
                if i.upper() in ALPHABETS:                  #counting number of letters in column excluding spaces and punctuations
                    n += 1
                if i.upper() in d and i.upper() in ALPHABETS:  #counting occurrence of each letter
                    d[i.upper()] += 1
                elif i.upper() not in d and i.upper() in ALPHABETS:
                    d[i.upper()] = 1
            for i in ALPHABETS:
                if i not in d:                              #setting count 0 for the letter that didnt occur in that column
                    d[i] = 0
            ic = 0
            for i in ALPHABETS:
                if n >= 2:                                  #only using formula for n>=2 to prevent division by 0
                    ic += (d[i] * (d[i] - 1)) / (n * (n - 1))  #using formula to calculate ic
                else:
                    break                                   #skipping loop if n<2 and hence preventing division by 0
            total_ic += ic
        avgic = total_ic / s                                #avgic is total ic div by number of columns (=shift length for that iteration)
        iclist += [avgic]                                   #storing avg ic in a list to compare later
    return iclist


def break_vigenere(ciphertext, max_key_len=20):             #defining the break_vigenere function
    filteredtext = ''
    for i in ciphertext:                                    #filtering text to remove spaces and punctuations
        if i.upper() in ALPHABETS:
            filteredtext += i
    ic_values = ic_list(filteredtext, max_key_len)
    winningic = max(ic_values)                              #winning shift is for max ic value
    keylength = ic_values.index(winningic) + 1              #getting key length
    columns = []
    shift = []
    key = ''
    for i in range(keylength):                              #again splitting filteredtext in same number of columns as winning length for key and making a list
        columns += [filteredtext[i::keylength]]
    for j in columns:
        winningshift = break_caesar(j)[0]                   #for each column we find caesar shift
        shift += [(26 - winningshift) % 26]                 #since winningshift is amount of forward shift to get english we do (26-winningshift)%26 to find shift from A
    for k in shift:
        key += chr(65 + k)                                  #making the key using each shift from column and appending to make its length equal to winning length
    return (key, vigenere(ciphertext, key, decrypt=True), keylength, ic_values)  #returning original english text by passing key and decrypt=True