class pQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, data):
        self.queue.append(data)

    def dequeue(self):
        if len(self.queue) == 0:  # ensure queue is not empty
            print('Queue is empty')
            return
        idx = self.get_the_lowest()
        return self.queue.pop(idx)

    def peek(self):
        if len(self.queue) == 0:
            print('Queue is empty')
            return
        idx = self.get_the_lowest()
        return self.queue[idx]

    def get_the_lowest(self):
        idx = 0
        min_tdist = self.queue[0].tdist  # the first element has thesmallest tdist( lets assume)
        for i in range(1, len(self.queue)):
            if self.queue[i].tdist < min_tdist:
                idx = i
                min_tdist = self.queue[i].tdist
        return idx
class City_obj:
    def __init__(self, name, parent, actualdist, tdist):
        self.name = name
        self.parent = parent
        self.act_dist = actualdist  # only actual distance + parent actual distance
        self.tdist = tdist  # total distance including (h + actual)
def collect_cities():  # reading and setting the cities(recursive call) (v1)
    global cities, inp
    curre_line = inp.readline().strip().split() # reading line here
    if len(curre_line) == 0:
        return  # nothing left to read
    else:
        adjacent_holder = []
        name = None
        h_val = None
        counter = 0  # loop iterrator
        while counter < len(curre_line):
            if counter == 0:
                name = curre_line[counter]  # each lines 0th index gives me city name
                counter += 1
            elif counter == 1:
                h_val = curre_line[counter]  # each lines 1st index gives me city (h) value
                counter += 1
            else:
                adj_node_name = curre_line[counter]  # each lines 2nd index gives me the first adjacent city(child nodes) name
                curr_adj_node_distance = curre_line[counter+1]  # each lines 3rd index gives me the (current city) to (first adjacent city) actual distance
                adj_node_tuple = adj_node_name, int(curr_adj_node_distance) # TUPLE here
                adjacent_holder.append(adj_node_tuple)  # saved the adj node
                counter += 2  # forcing it to index 4 then 6, 8, 10 etc to repeat the (ELSE) block code.
        cities[name] = int(h_val), adjacent_holder
        collect_cities()
def find_the_goal():
    global cities
    for k, v in cities.items():
        hval = v[0]
        if hval == 0:
            return k
def start_and_goal():
    global cities
    goal = find_the_goal()  # get the goal node
    start = None
    total_cities_without_dest = len(cities) - 1 # without destination city
    print(f"Destination is: {goal}\nKindly TYPE The Corresponding Number For Your Starting City, Please.")
    counter = 1
    for k in cities.keys(): # for printing the Cities sequentially
        if k != goal:
            print(f" [ {counter} ]- {k}")
            counter += 1

    # checking if the city number is valid or not
    scity_num = None
    try_time = 0
    while True:  # checking if the city number is valid or not(then give another chance)
        scity_num = int(input("Type Starting City Number Here >>: "))
        if 1 <= scity_num <= total_cities_without_dest: # valid city number
            print()
            break
        else:
            try_time += 1
            print(f"Please provide a valid city number")
            if try_time == 10:
                print(f"Please, make sure to provide a valid city number. Try again")
                start_and_goal()  # start from the first ( rare case )
                break

 # now I'm sure the city number is valid! let's get it done
    final_counter = 1
    for j in cities.keys():
        if final_counter == scity_num:
            start = j
            break
        else:
            final_counter += 1

    print(f"Starting City: {start}\nDestination City: {goal}")
    print()
    return start, goal
def a_star_algo(start, goal):
    global cities
    pqueue = pQueue()  # OUR PRIORITY QUEUE!
    city_obj_holder = {}  # to hold city objects ( CHANGED )
    goal_reached = False  # False means - not reached yet to the goal node. so - False

    start_city_details = cities[start]
    parent = None
    h_val = start_city_details[0]
    actual_val = 0
    total_dist = h_val + actual_val
    start_city_object = City_obj(start, parent, actual_val, total_dist)
    pqueue.enqueue(start_city_object)  # enqueued first city object

    new_lst = [] # value list for each key in (city_obj_holder)
    new_lst.append(start_city_object)
    city_obj_holder[start] = new_lst  # starting city node enqueued inside p-queue

    while goal_reached == False:  # run until we reach to the goal node
        popped_cobj = pqueue.dequeue()  # popped the elem
        if popped_cobj.name == goal:
            goal_reached = True
            path = get_path(popped_cobj, city_obj_holder)
            distance = popped_cobj.act_dist
            return path, distance
        else:
            popped_cname = popped_cobj.name  # parents name
            popped_cact_dist = popped_cobj.act_dist  # parents actual distance
            child_cities = cities[popped_cname][1]  # list of adjacent cities (list consists of tuples)

            for adj_tuples in child_cities:
                adj_c_name = adj_tuples[0]
                if adj_c_name != popped_cname:  # not taking PARENT again. ( the input is bidirectional )
                    adj_act_dist = adj_tuples[1]  # A to B (actual distance)
                    adj_c_hvalue = cities[adj_c_name][0]  # adjacent city hurestic value (CATCHING USING ADJ NAME [needed])

                    new_act_value = popped_cact_dist + adj_act_dist  # parent act value + parent to child act value
                    new_total_dist = adj_c_hvalue + new_act_value  # hurestic + (parent to me actual value ) *
                    city_object = City_obj(adj_c_name, popped_cobj, new_act_value, new_total_dist)
                    pqueue.enqueue(city_object)  # enqueued adj city objects

                    if adj_c_name not in city_obj_holder:  # checking the dictionary
                        new_lst = [] # value list for each key in (city_obj_holder)
                        new_lst.append(city_object)
                        city_obj_holder[adj_c_name] = new_lst  # holder e rekhe dilam
                    else:
                        city_obj_holder[adj_c_name].append(city_object)
def get_path(obj, holder):
    if obj.parent == None:
        lst = []
        lst.append(obj)
        return lst
    else:
        var = get_path(obj.parent, holder)
        var.append(obj)
    return var
def print_accordingly(path, total_distance):
    print('Path', end=": ")
    for j in range(len(path)):
        if j != len(path) - 1:
            print(path[j].name, end=" -> ")
        else:
            print(f"{path[j].name}")
    print(f"Total Distance: {total_distance} km")

#########################################################################################################################################################################
#################################################################### CODE STARTS HERE ##########################################################################

inp = open("E:/CSE422_Lab_Assignment01_AStarSearch_Input.txt", "r")
cities = {}  # all city holder( after reading )
collect_cities()  # reading and setting the cities(recursive call) (v1)
start, goal = start_and_goal()  # Initializing start and goal( return start, goal )
path, total_distance = a_star_algo(start, goal)  # A Star algorithm
print_accordingly(path, total_distance)  # printing output
