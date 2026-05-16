# Name: Maksim Lavar
# Assignment: Planetary Weights with dictionaries
# Reflection:
#   Share what you liked about this assignment? - I liked hoe this assignment showcased multiple new concepts to an older assignment that was much easier in python 1.
#   Share what you struggled with? - dictionaries was the most challenging part, took my a while to figure out how to call the second dictionary.
#   How did you like working with dictionaries and pickling concepts? - I liked working with these concepts, It opened my eyes to how much python can do when it comes to data storage.
#   Share exactly 2 things you learned on this assignment:
#  How to use pickling to save and load data.
#  better understood the different uses for dictionaries.

import pickle

def main():
    # Dictionary that stores planet and its gravity compared to earth.
    dictPlanetaryWeights = {
        "Mercury": 0.38,
        "Venus":   0.91,
        "Moon":   0.165,
        "Mars":    0.38,
        "Jupiter": 2.34,
        "Saturn":  0.93,
        "Uranus":  0.92,
        "Neptune": 1.12,
        "Pluto":  0.066,
    }

    # Tries to open the saved file with the previous entries, if there are no previous entries, creates a dictionary instead.
    try:
        with open("mlPlanetaryWeights.db", "rb") as file:
            dictPlanetHistory = pickle.load(file)
    except:
        dictPlanetHistory = {}
    # This loop keeps running unless the user quits or provides a no name.
    while True:
        # This loop asks for a name until a valid name is provided.
        while True:
            sNameML = input("What is your name (enter key to quit): ").strip().title()

            if sNameML == "":
                break
            # Checks is the name exists in the history.
            if sNameML in dictPlanetHistory:
                print(f"{sNameML} is already in the history file.  Enter an unique name.")
            else:
                break

        if sNameML == "":
            break
        # Asks for weight until a valid number is entered.
        while True:
            try:
                fEarthWeightML = float(input("What is your weight: "))
                break
            except:
                print("Please enter a numeric value.")

        # Goes through each planet and multiplies the earth weight by their gravity factor and stores it in the dictionary
        dictPersonWeights = {}
        for sPlanetNameML, fGravityFactorML in dictPlanetaryWeights.items():
            dictPersonWeights[sPlanetNameML] = fEarthWeightML * fGravityFactorML

        # Prints each planet and its weight.
        print(f"{sNameML}, here are your weights on our Solar System's planets.")
        for sPlanetML, fWeightML in dictPersonWeights.items():
            print(f"{'Weight on ' + sPlanetML + ':':<20}{fWeightML:>10.2f}")

            dictPlanetHistory[sNameML] = dictPersonWeights

        # Asks user if he wants to see the previous results from other users.
        sHistoryML = input("Would you like to see the history y/n: ").strip().lower()
        if sHistoryML == "y":
            for sHistNameML, dictPersonWeights in dictPlanetHistory.items():
                print(f"{sHistNameML}, here are your weights on our Solar System's planets.")
                for sPlanetML, fWeightML in dictPersonWeights.items():
                    sLabelML = f"Weight on {sPlanetML}:"
                    print(f"{sLabelML:<20}{fWeightML:>10.2f}")

    # Saves dictPlanetHistory to the .db file.
    with open("mlPlanetaryWeights.db", "wb") as file:
        pickle.dump(dictPlanetHistory, file)


main()









