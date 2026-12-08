import random
def rouletteSelection(popultaion,lenghtsofTours):
    fitness = (1/(length) for length in lenghtsofTours)
    return random.choices(popultaion,weights=fitness,k=1)[0]

