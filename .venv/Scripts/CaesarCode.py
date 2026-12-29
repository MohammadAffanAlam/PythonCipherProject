from collections import Counter

# Eine funktion, um einen Text zu verschieben
def caesarShift(inputString, shiftInt):
    outputString = ""

    for letter in inputString: # Schlieft durch das Wort
        if (ord(letter) >= 65 and ord(letter) <= 90): # vernachlässigt Buchstaben, die nicht englisch sind
            letter = ord(letter)
            letter += int(shiftInt)
            while (letter > 90):
                letter -= 26
            letter = chr(letter)
        outputString += letter

    return(outputString)

# Eine funktion, um gültige Eingabe für die Verschiebungsnummer zu bekommen
def shiftIntInput():
    print("Geben sie einen Verschiebungswert ein (müss positiv sein)")
    shiftInt = input()

    while (not shiftInt.isdigit()):
        print("Geben sie einen Verschiebungswert ein (müss positiv sein)")
        shiftInt = input()

    return(shiftInt)

# Erste stufe (Eine String zu verschlüsseln)
def level1():
    print("Geben sie ein string ein")
    userInput = input()
    userInput = userInput.upper()

    shiftInt = shiftIntInput()

    print(caesarShift(userInput, shiftInt))

# Zweite stufe (Eine .txt Datei zu verschlüsseln)
def level2():
    inputFile = open("inputFile.txt", "r")
    outputFile = open("outputFile.txt", "w")

    shiftInt = shiftIntInput() # Bekommt einen Verschiebungswert
    outputFile.write(caesarShift(inputFile.read().upper(), shiftInt))

    inputFile.close()
    outputFile.close()

# Dritte stufe (Eine .txt Datei zu entschlüsseln). Diese stufe benutzt "Brute-Force" methode
def level3():
    inputFile = open("inputFile.txt", "r")
    outputFile = open("outputFile.txt", "w")

    textContent = inputFile.read()
    textContent = textContent.upper()

    textDecrypted = False
    i = 0

    # Schlieft durch alle mögliche Verschiebungswerte
    while (not textDecrypted and i < 26):
        textContent = caesarShift(textContent, 1)
        print(textContent[:80])
        print("Ist text entschlüsselt? (y/n)") # Fragt den Benutzer, ob die Verschiebung richtig ist
        i += 1
        userInput = input()
        userInput = userInput.lower()

        while (userInput != "y" and userInput != "n"):
            print("Geben sie bitte eine gültige Antwort (y/n)")
            userInput = input()
            userInput = userInput.lower()

        if (userInput == "y"):
            textDecrypted = True
            outputFile.write(textContent)
            print("Text ist entschlüsselt")

    # Wenn jede Verschibung falsch ist, dass bedeutet, dass der Eingabetext quatsch ist
    if (not textDecrypted):
        print("Text ist quatsch")

    inputFile.close()
    outputFile.close()

# Dritte stufe (Eine .txt Datei zu entschlüsseln). Diese stufe benutzt statistische Häufigkeit
def level4():
    inputFile = open("inputFile.txt", "r")
    outputFile = open("outputFile.txt", "w")

    textContent = inputFile.read()
    textContent = textContent.upper()
    textDecrypted = False

    # Die statistische Buchstabehäufigkeit für deutsch
    germanLetterFrequency = [0.0651, 0.0189, 0.0306, 0.0508, 0.174, 0.0166, 0.0301, 0.0476, 0.0755, 0.0027,
                                    0.0121, 0.0344, 0.0253, 0.0978, 0.0251, 0.0079, 0.0002, 0.07, 0.0727, 0.0615,
                                    0.0435, 0.0067, 0.0189, 0.0003, 0.0004, 0.0113]
    shiftValues = [] # List, das die Verschiebungswerte sortiert, damit die besten Werten erst sind
    shiftChi = [] # Die Chi-squared Werte für jede Verschiebungswert

    # Versucht jede Verschiebung, um zu finden, welche Verschiebung am besten passt
    for i in range(0, 26):
        letters = Counter(caesarShift(textContent, i))
        index = 0
        for letter in letters:
            if (ord(letter) < 65 or ord(letter) > 90):
                continue
            # Findet die statistische Häufigkeit von einer Buchstabe und vergleicht es mit der normalen Häufigkeit durch eine Formel (Chi-squared)
            # Wenn der Chi-squared Wert weniger als der kleinste Wert ist, dass bedeutet es passt besser
            generalFrequency = germanLetterFrequency[ord(letter) - ord('A')]
            letterFrequency = letters[letter] / len(textContent)
            index += ((letterFrequency - generalFrequency) ** 2) / generalFrequency

        shiftValues.insert(0, i)
        shiftChi.insert(0, index)

        # Bubble sort aber nur für das eingefügte Wert
        # Die Verschiebungswerte, die das kleinste Chi-Squared Wert haben, sind die ersten
        for j in range(0, len(shiftChi) - 1):
            if (shiftChi[j] > shiftChi[j + 1]):
                temp = shiftChi[j]
                shiftChi[j] = shiftChi[j + 1]
                shiftChi[j + 1] = temp

                temp = shiftValues[j]
                shiftValues[j] = shiftValues[j + 1]
                shiftValues[j + 1] = temp
            else:
                break

    # Schlieft durch die Verschiebungswerte. Startet mit der statistischen am besten passenden Verschiebung
    for shift in shiftValues:
        print(caesarShift(textContent[:80], shift))
        print("Ist text entschlüsselt? (y/n)")  # Fragt den Benutzer, ob die Verschiebung richtig ist
        userInput = input()
        userInput = userInput.lower()

        while (userInput != "y" and userInput != "n"):
            print("Geben sie bitte eine gültige Antwort (y/n)")
            userInput = input()
            userInput = userInput.lower()

        if (userInput == "y"):
            textDecrypted = True
            print("Text ist entschlüsselt")
            print("Verschiebungswert ist:", (26 - shift))
            outputFile.write(caesarShift(textContent, shift))
            break

    # Wenn jede Verschibung falsch ist, dass bedeutet, dass der Eingabetext quatsch ist
    if (not textDecrypted):
        print("Text ist quatsch")

    inputFile.close()
    outputFile.close()

# Wenn das Program startet, kann der Benutzer eine Stufe wählen
print("Dieses Program erlaubt den Benutzer, ein String oder .txt Datei mit Caesar cipher zu verschlüsseln und zu entschlüsseln")
print("Geben sie 1 ein, um ein String zu verschlüsseln")
print("Geben sie 2 ein, um ein txt Datei zu verschlüsseln")
print("Geben sie 3 ein, um ein txt Datei durch Brute-Force zu entschlüsseln")
print("Geben sie 4 ein, um ein txt Datei durch Buchstabehaüfigkeit zu entschlüsseln")
print("Geben sie 0 ein, um das Program zu enden")
userInput = input()

# Der Benutzer muss eine gultige Eingabe geben
while (userInput != "1" and userInput != "2" and userInput != "3" and userInput != "4" and userInput != "0"):
    print("Geben sie 1 ein, um ein String zu verschlüsseln")
    print("Geben sie 2 ein, um ein .txt Datei zu verschlüsseln")
    print("Geben sie 3 ein, um ein .txt Datei durch Brute-Force zu entschlüsseln")
    print("Geben sie 4 ein, um ein .txt Datei durch Buchstabehaüfigkeit zu entschlüsseln")
    print("Geben sie 0 ein, um das Program zu enden")
    userInput = input()

if (userInput == "1"):
    level1()
elif (userInput == "2"):
    level2()
elif (userInput == "3"):
    level3()
elif (userInput == "4"):
    level4()