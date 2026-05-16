# Name: Maksim lavar
# Assignment: Numerology Classes
# Reflection:
# I liked how this assignment demonstrated the use of classes.
# I struggled with the function loops, and extracting the specific values of the words.
# Any assignment that uses functions can be written in a class and called in a seperate program.
# learned how to use classes and organize them into private functions.
# learned that adding __ infront of a method restricts it from being accessed outside of the class its in. Making it private.



class Numerology:

    __sLetterMap = {
        'A': 1, 'J': 1, 'S': 1,
        'B': 2, 'K': 2, 'T': 2,
        'C': 3, 'L': 3, 'U': 3,
        'D': 4, 'M': 4, 'V': 4,
        'E': 5, 'N': 5, 'W': 5,
        'F': 6, 'O': 6, 'X': 6,
        'G': 7, 'P': 7, 'Y': 7,
        'H': 8, 'Q': 8, 'Z': 8,
        'I': 9, 'R': 9
    }
    #List Vowels
    __sVowels =  'AEIOU'

    # Stores the name and DOB
    def __init__(self, sName, sDOB):
        self.__sName = sName
        self.__sDOB = sDOB

    def __reduce(self, iNumber):
        # This loop adds each digit of the number.
        while (iNumber > 9):
            iTotal = 0
            # This converts int to string so the loop can get each character.
            for sCh in str(iNumber):
                iTotal += int(sCh)
            iNumber = iTotal
        return iNumber

        #Returns the name and DOB
    def getName(self):
        return self.__sName
    def getDOB(self):
        return self.__sDOB

    # This function extracts the day portion from the DOB and reduces it.
    def getBirthday(self):

        sParts = self.__sDOB.replace('/', '-').split('-')
        iDay = int(sParts[1])
        return self.__reduce(iDay)

    def getLifePath(self):
    #This removes all / and - so only the digits are displayed.
        sDigits = self.__sDOB.replace('-', '').replace('/', '')
        iTotal = 0
    # This loops through each digit and adds up the total.
        for sCh in sDigits:
            iTotal += int(sCh)
        return self.__reduce(iTotal)

    def getAttitude(self):
        # This splits the date into 3 separate parts.
        sParts = self.__sDOB.replace('/', '-').split('-')
        sMonthDay = sParts[0] + sParts[1]
        iTotal = 0
        # Grabs the 1st and 2nd part of the date and makes it into 1 digit.
        for sch in sMonthDay:
            iTotal += int(sch)
        return self.__reduce(iTotal)

    def getSoul(self):
        # Converts characters to upper
        sUpper = self.__sName.upper()
        iTotal = 0

        for sCh in sUpper:
            # If the character is a vowel then add a value.
            if sCh in self.__sVowels:
                iTotal += self.__sLetterMap.get(sCh, 0)
        return self.__reduce(iTotal)

    def getPersonality(self):

        sUpper = self.__sName.upper()
        iTotal = 0
        for sCh in sUpper:
            # Checks if the character is a letter. Only add the value if the character is a constant.
            if sCh.isalpha() and sCh not in self.__sVowels:
                iTotal += self.__sLetterMap.get(sCh, 0)
        return self.__reduce(iTotal)

    def getPowerName(self):
        # Soul + Personality combined, then reduced
        iCombined = self.getSoul() + self.getPersonality()
        return self.__reduce(iCombined)