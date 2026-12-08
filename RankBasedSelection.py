import random


def rankSolution(population , listOfTourLenghts):
  syncList = list(zip(population,listOfTourLenghts))
  syncList = sorted(syncList,key=lambda x: x[1],reverse=True)
  popSort = [travelList[0] for travelList in syncList]
  ranks = list(range(1, len(syncList) + 1))
  return random.choices(popSort,weights=ranks,k=1)[0]
