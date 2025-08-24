import random

def calc_fitness(chromosome, n, t):
    timeslot_holder = {}
    overlap_penalty = 0
    consistency_penalty = 0
    start = 0
    slicer = n
    for timeslot_number in range(t): # setting timeslot_holder
        this_timeslot_var = chromosome[start:slicer]
        timeslot_holder[timeslot_number] = this_timeslot_var
        start += n
        slicer += n
    #print(timeslot_holder)

    for ith_timeslot in range(t): # overlap penalty calculate
        initial_overlap_calc = 0
        courses = timeslot_holder[ith_timeslot]  # Get courses for this timeslot
        for ith_course in courses:
            if int(ith_course) == 1:
                initial_overlap_calc += 1
        if initial_overlap_calc > 1:# penalty if there is atleast one overlap
            overlap_penalty += (initial_overlap_calc - 1)

    for jth_course in range(n):#  consistency penalty Calculate
        initial_consis_calc = 0
        for each_timeslot in range(t):
            courses = timeslot_holder[each_timeslot]  # courses for this timeslot
            if int(courses[jth_course]) == 1:
                initial_consis_calc += 1
        consistency_penalty += abs(initial_consis_calc - 1)

    fitness = -(overlap_penalty + consistency_penalty)
    return fitness

def chooseparents(all_fitness_score, population_):
    lowest_fitness = min(all_fitness_score)
    if lowest_fitness <= 0:  # making all the scores positive ( to get the probability easily )
        new_fitness_record = []
        for each_score in all_fitness_score:
            converted_pos_score = each_score + 1 - lowest_fitness
            new_fitness_record.append(converted_pos_score)
        all_fitness_score = new_fitness_record

    tot_fitness = 0 # get total
    for j in all_fitness_score:
        tot_fitness += j

    probalility = []  # storing the probability
    for each_score in all_fitness_score:
        probalility_each = each_score / tot_fitness
        probalility.append(probalility_each)

    get_parents = random.choices(population_, weights=probalility, k=2)
    return get_parents

def crossover(par1, par2):
    p1 = random.randint(1, (len(par1)-2))
    p2 = random.randint(1, (len(par2)-2))
    if p2 < p1:  # swap
        var = p1
        p1 = p2
        p2 = var

    for_c1 = par2[p1:p2]
    for_c2 = par1[p1:p2]

    child1_ = par1[:p1] + for_c1 + par1[p2:]
    child2_ = par2[:p1] + for_c2 + par2[p2:]
    return child1_, child2_

def mutation(chromo, m):
    for gene in range(len(chromo)):
        temp = random.random()
        if temp < m:  # rare case
            chromo[gene] = 1-chromo[gene]  # if 0 alternate to 1, vice versa
    return chromo


def init_pop(population_size, n, t):
    population = []  # initial pop
    each_chromo_len = n * t
    for each_chromo in range(population_size):
        chromo = [0]*each_chromo_len  # initial
        for set_ith_gene in range(each_chromo_len):
            chromo[set_ith_gene] = random.randint(0, 1)
        population.append(chromo)
    return population

def genetic_algorithm(n, t, gnrtn, population_size, mutation_rate):
    population_ = init_pop(population_size, n, t) # n = num_of_courses, t = num_of_timeslots (list return korbe)
    save_highest_fitness = -1000  # for worst case (if unable to find fitness 0(best))
    save_highest_fitness_chromo = None  # for worst case (if unable to find fitness 0(best))

    for i in range(gnrtn):  # run till the last generation
        all_fitness_score = []
        for each_Chromo in population_:  # getting all the fitness scores here
            each_Chromo_fitness = calc_fitness(each_Chromo, n, t)
            all_fitness_score.append(each_Chromo_fitness)

        highest_fitness_score = max(all_fitness_score)  # get the highest score now( if terminate ? )
        highest_fitness_idx = all_fitness_score.index(highest_fitness_score) # get the highest fitness index
        highest_fitness_chromosome = population_[highest_fitness_idx] # the chromosome
        if highest_fitness_score > save_highest_fitness:
            save_highest_fitness = highest_fitness_score  # if generaton exceeds
            save_highest_fitness_chromo = highest_fitness_chromosome  # if generaton exceeds

        if highest_fitness_score == 0:  # FOUND the BEST SOLUTION so terminate
            return highest_fitness_score, highest_fitness_chromosome  # highest possible choromosome found(break the loop)

        population_next = [] # next gen population will be here
        while population_size > len(population_next):
            # select parent(2)
            parent1, parent2 = chooseparents(all_fitness_score, population_) # this will give me two parents
            #print(parent1, parent2)

            child1, child2 = crossover(parent1, parent2) # two child after two point crossing over (PART-2)

            child1 = mutation(child1, mutation_rate) # mutation of child1
            child2 = mutation(child2, mutation_rate) # mutation of child2

            #store these childs into the new population holder (population_next)
            population_next.append(child1)
            population_next.append(child2)

        # update the population (replace the previous population with the new one)
        population_ = population_next

    return save_highest_fitness, save_highest_fitness_chromo  # generation exceeds the limit and still unable to find the best fitness(0)
    #return 1, 0

def print_accordingly(schedule, fitness): # printing function
    for j in schedule:
        print(j, end='')
    print()
    print(fitness)
################################################# START ###########################################

inp = open('G:/fall_24/CSE422/lab/CSE422_01_Lab_Assignment02_GeneticAlgorithm_Input.txt', 'r')
first_line = inp.readline().strip().split(" ")
num_of_courses = int(first_line[0])
num_of_timeslots = int(first_line[1])

if num_of_timeslots >= num_of_courses:  # must fulfil
    pass
else:
    num_of_timeslots = num_of_courses

population_size = 20  # hard coded popsize
gnrtn = 30  # hard coded generations
mutation_rate = 0.01  # initial(to get into the rare case)
fitness, chromosome = genetic_algorithm(num_of_courses, num_of_timeslots, gnrtn, population_size, mutation_rate)
print_accordingly(chromosome, fitness)