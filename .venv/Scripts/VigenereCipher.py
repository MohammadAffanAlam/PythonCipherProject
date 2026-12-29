from collections import Counter

# Funktion, um ein Text, der verschlüsselt ist, zu entschlüsseln
def vigenereEncryption(inputString, keyWord):
    outputString = ""
    keyWord = keyWord.upper()
    i = 0 # eine Variable, die das Schlüsselwort zu schliefen

    # schlieft durch eingabetext
    for letter in inputString:
        # prüft, ob die Buchstabe ein grosse englische Buchstabe ist, um Nummer und deutsche Buchstabe wie mit umlaut zu uberspringe
        if (ord(letter) >= 65 and ord(letter) <= 90):
            letter = ord(letter)
            letter += ord(keyWord[i]) - ord('A') # verschiebt die Buchstabe mit der richtigen Buchstabe von Schlüsselwort
            # schlieft uber das Alphabet, wenn die Nummer der Buchstabe Grosser als 90 (grosse Z) ist
            while (letter > 90):
                letter -= 26
            letter = chr(letter)
            i += 1
            if (i > len(keyWord) - 1): # schlieft uber das Schlüsselwort
                i = 0
        outputString += letter # fugt die Buchstabe ein

    return(outputString)

# Funktion, um ein Text, der verschlüsselt ist, zu entschlüsseln
def vigenereDecryption(inputString, keyWord):
    outputString = ""
    keyWord = keyWord.upper()
    i = 0 # eine Variable, die das Schlüsselwort zu schliefen

    # schlieft durch eingabetext
    for letter in inputString:
        # prüft, ob die Buchstabe ein grosse englische Buchstabe ist, um Nummer und deutsche Buchstabe wie mit umlaut zu uberspringe
        if (ord(letter) >= 65 and ord(letter) <= 90):
            letter = ord(letter) # konvertiert als Nummer
            letter -= ord(keyWord[i]) - ord('A') # verschiebt die Buchstabe mit der richtigen Buchstabe von Schlüsselwort
            # schlieft uber das Alphabet, wenn die Nummer der Buchstabe kleiner als 65 (grosse A) ist
            while (letter < 65):
                letter += 26
            letter = chr(letter) # konvertiert als Buchstabe
            i += 1
            if (i > len(keyWord) - 1): # schlieft uber das Schlüsselwort
                i = 0
        outputString += letter # fugt die Buchstabe ein

    return (outputString)

# Funktion, um die durchschnittlich "index of coincidence" zu finden, für eine bestimmte Key-Länge
# Der Index of Coincidence ist ein Maß dafür, wie wahrscheinlich es ist, dass zwei zufällig gewählte Buchstaben gleich sind.
# Wenn das Index of coincidence ahnlich zu das normale Index für deutsch (0.762) ist, dann es ist wahrscheinlich das diese Key-Länge richtig ist
def indexOfCoincidence(string, keyLength):
    newString = ''.join(char for char in string if (ord(char) >= 65 and ord(char) <= 90))  # Erlaubt nur englische Buchstaben
    averageIndex = 0

    for i in range(keyLength): # Findet den Index für jede "Gruppe" (Buchstaben, die von der gleichen Buchstabe verschoben sind), Abhangig von Key-Länge
        substring = newString[i::keyLength] # Findet alle Buchstaben von einer Gruppe
        if (len(substring) <= 1): # Diese Methode braucht mehr als eine Buchstabe
            continue
        index = 0
        letters = Counter(substring) # Macht ein Counter für alle Buchstaben (funktioniert ahnlich zu einer Liste)

        # Die Mathe für das Index
        for letter in letters:
            index += letters[letter] * (letters[letter] - 1)

        index /= len(substring) * (len(substring) - 1)
        averageIndex += index

    return averageIndex / keyLength # Gibt den Durchschnittsindex zurück


# Eine Funktion, um der Schlüssel mit einer Längeeingabe zu finden
def keywordRecovery(string, keyLength):
    newString = ''.join(char for char in string if (ord(char) >= 65 and ord(char) <= 90))
    # Die statistische Buchstabehäufigkeit für deutsch
    germanLetterFrequency = [0.0651, 0.0189, 0.0306, 0.0508, 0.174, 0.0166, 0.0301, 0.0476, 0.0755, 0.0027, 0.0121, 0.0344, 0.0253, 0.0978, 0.0251, 0.0079, 0.0002, 0.07, 0.0727, 0.0615, 0.0435, 0.0067, 0.0189, 0.0003, 0.0004, 0.0113]
    keyWord = ""

    # Schlieft für für jede "Gruppe" (Buchstaben, die von der gleichen Buchstabe verschieben sind), Abhangig von Key-Länge
    for i in range(keyLength):
        substring = newString[i::keyLength] # Findet alle Buchstaben von einer Gruppe
        shiftMatch = 'A'
        lowestValue = 999
        for j in range(65, 91): # Versucht jede Verschiebung, um zu finden, welche Buchstabe am besten passt
            letters = Counter(vigenereDecryption(substring, chr(j))) # Macht ein Counter für alle Buchstaben NACH einer Verschlüsselung (funktioniert ahnlich zu einer Liste)
            chiSquared = 0
            for letter in letters:
                # Findet die statistische Häufigkeit von einer Buchstabe und vergleicht es mit der normalen Häufigkeit durch eine Formel (Chi-squared)
                generalFrequency = germanLetterFrequency[ord(letter) - ord('A')]
                letterFrequency = letters[letter] / len(substring)
                chiSquared += ((letterFrequency - generalFrequency) ** 2) / generalFrequency
            if (chiSquared < lowestValue): # Wenn der Chi-squared Wert weniger als der kleinste Wert ist, dass bedeutet es passt besser
                shiftMatch = chr(j)
                lowestValue = chiSquared

        keyWord += shiftMatch # fugt die Buchstabe ein
    return keyWord

# Eine funktion, um gultige Eingabe für das Schlüsselwort zu bekommen
def keywordInput():
    print("Geben sie ein Schlüsselwort ein")
    keyWord = input()

    while (not keyWord.isalpha()): # Die Eingabe kann nicht Nummer oder andere Zeichnen haben
        print("Geben sie ein Schlüsselwort ein")
        keyWord = input()

    return(keyWord)

# Erste stufe (Eine String zu verschlüsseln)
def level1():
    print("Geben sie ein string ein")
    userInput = input()
    userInput = userInput.upper()

    shiftWord = keywordInput() # Bekommt Schlüssel durch Methode

    print(vigenereEncryption(userInput, shiftWord))

# Zweite stufe (Eine .txt Datei zu verschlüsseln)
def level2():
    inputFile = open("inputFile.txt", "r") # Offnet die beide Datei
    outputFile = open("outputFile.txt", "w")

    shiftWord = keywordInput() # Bekommt Schlüssel durch Methode
    outputFile.write(vigenereEncryption(inputFile.read().upper(), shiftWord)) # Schreibt den verschlüsselten Text in der Ausgabedatei

    inputFile.close()
    outputFile.close()

# Dritte stufe (Eine .txt Datei zu entschlüsseln)
def level3():
    inputFile = open("inputFile.txt", "r")
    outputFile = open("outputFile.txt", "w")

    textContent = inputFile.read()
    textContent = textContent.upper()

    # Findet die Schlüssellänge durch das beste Index of Coincidence
    predictedKeyLength = 0
    bestIndexofCoincidence = 0
    for i in range(2, 11):
        ioc = indexOfCoincidence(textContent, i)
        if (abs(0.762 - ioc) < abs(0.762 - bestIndexofCoincidence)):
            predictedKeyLength = i
            bestIndexofCoincidence = ioc

    key = keywordRecovery(textContent, predictedKeyLength) # Findet den Schlüssel für eine bestimmte Länge

    # Verkürzt den Text, wenn es Wiederholungen gibt
    if ((key + key)[1:-1].find(key) != -1):
        for i in range(1, int(len(key) / 2) + 1):
            if (len(key) % i != 0):
                continue
            if (key.count(key[0:i]) == (len(key) / i)):
                key = key[0:i]
                break

    # Entschlüsselt den Text
    decryptedText = vigenereDecryption(textContent, key)
    print(decryptedText[:80])
    print("Der Schlüssel ist: " + key)
    outputFile.write(decryptedText)

    inputFile.close()
    outputFile.close()

# Wenn das Program startet, kann der Benutzer eine Stufe wahlen
print("Dieses Program erlaubt den Benutzer, ein String oder .txt Datei mit Vigenère cipher zu verschlüsseln und zu entschlüsseln")
print("Geben sie 1 ein, um ein String zu verschlüsseln")
print("Geben sie 2 ein, um ein .txt Datei zu verschlüsseln")
print("Geben sie 3 ein, um ein .txt Datei zu entschlüsseln (funktioniert nur wenn die Länge des Schlüssels zwischen 2 und 10 buchstaben ist)")
print("Geben sie 0 ein, um das Program zu beenden")
userInput = input()

# Der Benutzer muss eine gultige Eingabe geben
while (userInput != "1" and userInput != "2" and userInput != "3" and userInput != "0"):
    print("Geben sie 1 ein, um ein String zu verschlüsseln")
    print("Geben sie 2 ein, um ein .txt Datei zu verschlüsseln")
    print("Geben sie 3 ein, um ein .txt Datei zu entschlüsseln (funktioniert nur wenn die Länge des Schlüssels zwischen 2 und 10 buchstaben ist)")
    print("Geben sie 0 ein, um das Program zu beenden")
    userInput = input()

if (userInput == "1"):
    level1()
elif (userInput == "2"):
    level2()
elif (userInput == "3"):
    level3()