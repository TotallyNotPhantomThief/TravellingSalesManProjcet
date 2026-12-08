

import random


import random


def insertMutation(newGen):
    mutatedList = []
    for chromosome in newGen:
        if len(chromosome) > 1:
            fromIndex = random.randrange(len(chromosome))
            geneToInsert = chromosome.pop(fromIndex)

            target_index = random.randrange(len(chromosome) + 1)
            while target_index == fromIndex:
                target_index = random.randrange(len(chromosome) + 1)

            chromosome.insert(target_index, geneToInsert)
        mutatedList.append(chromosome)
    return mutatedList