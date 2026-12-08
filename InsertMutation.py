
import random


def insertMutation(newGen):
    mutatedList = []
    for chromosome in newGen:
        if len(chromosome) > 1:
            fromIndex = random.randrange(len(chromosome))
            geneToInsert = chromosome.pop(fromIndex)

            targetIndex = random.randrange(len(chromosome) + 1)
            while targetIndex == fromIndex:
                targetIndex = random.randrange(len(chromosome) + 1)

            chromosome.insert(targetIndex, geneToInsert)
        mutatedList.append(chromosome)
    return mutatedList