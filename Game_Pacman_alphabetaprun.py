## TASK-1 ###
#############

class Node:
    def __init__(self, left, right, depth):
        self.val = None
        self.left = left
        self.right = right
        self.depth = depth
        self.alpha = None
        self.beta = None

class MortalKombat:
    def __init__(self):
        self.players = {0: ['Scorpion', 0, -1], 1: ['Sub-Zero', 0, 1]}  # [player name, rounds_won, winning_indicator]
        self.winner = None
        self.rounds_played = 0
        self.round_winner_holder = {}

        self.max_depth = 5
        self.game_tree = self.create_tree(self.max_depth)  # expects a head of the game_tree

    def build_gameTree(self, obj, depth, max_depth):  # for recursive call
        if depth == max_depth - 1:
            obj.left = -1
            obj.right = 1
        else:
            new_depth = depth+1
            obj.left = Node(None, None, new_depth)  # setting left
            self.build_gameTree(obj.left, obj.left.depth, max_depth)  # go for left side
            obj.right = Node(None, None, new_depth)  # setting right
            self.build_gameTree(obj.right, obj.right.depth, max_depth)  # go for right side
        return obj  # for returning the original root

    def create_tree(self, max_depth):
        root_depth = 0
        root = Node(None, None, root_depth)  # returning this would have been enough
        root.alpha = float('-inf')  # roots alpha at - infinity
        root.beta = float('inf')  # roots beta + infinity
        set_tree = self.build_gameTree(root, root_depth, max_depth)  # avoiding risk
        return set_tree  # root of the game_tree

    def announce_winner(self):
        print(f"Game Winner: {self.winner}\nTotal Rounds Played: {self.rounds_played}\n")
        for k, v in self.round_winner_holder.items():
            print(f"Winner of Round {k}: {v}")

    def get_winner(self):
        get_max_winner = max(self.players[0][1], self.players[1][1])
        if get_max_winner == self.players[0][1]:
            self.winner = self.players[0][0]
        else:
            self.winner = self.players[1][0]
        self.announce_winner()  # print winner

    def start_game(self, st_player):
        total_round = 4
        r_winner = None
        curr_player = st_player
        for each_round in range(total_round):
            curr_round = each_round + 1
            maximize_player = curr_player
            r_winner = self.alpha_beta_pruning(self.max_depth, self.game_tree, self.game_tree, maximize_player)

            self.players[r_winner][1] += 1 # update this round winners - winning val
            self.round_winner_holder[curr_round] = self.players[r_winner][0]  # save this rounds winner
            self.rounds_played += 1
            if self.rounds_played == total_round - 1:
                self.get_winner()
                return
            curr_player = abs(curr_player - 1)  # ALTER > STARTING PLAYER AFTER EACH ROUND
            self.game_tree = self.create_tree(self.max_depth)  # AGAIN INITIALIZE GAME_TREE FOR NEXT ROUND

    def alpha_beta_pruning(self, max_depth, current_obj, root, maximize_player):
        if current_obj.depth == max_depth - 1:  # BASE CASE
            # if depth is even >> Max level(update alpha with highest val) else off >> MIN level(beta with min)
            if current_obj.depth % 2 == 0:  # max level (even) update alpha with max
                max_val = max(current_obj.left, current_obj.right)
                current_obj.val = max_val  # update this nodes value with max val as in MAX level
                if current_obj.alpha < max_val:
                    current_obj.alpha = max_val  # update ALPHA value

            else:  # min level (odd) update beta with min
                min_val = min(current_obj.left, current_obj.right)
                current_obj.val = min_val  # update this nodes value with min val as in MIN level
                if current_obj.beta > min_val:
                    current_obj.beta = min_val  # update beta value
            return current_obj.val  # imp

        else:
            current_obj.left.alpha = current_obj.alpha  # left childs alpha set to similar as current_obj
            current_obj.left.beta = current_obj.beta  # left childs beta set to similar as current_obj
            from_left = self.alpha_beta_pruning(max_depth, current_obj.left, root, maximize_player)  # IMPORTANT

            if current_obj.depth % 2 == 0:  # max level (even) update alpha with max
                if current_obj.alpha < from_left:  # update alpha value
                    current_obj.alpha = from_left
            else:  # odd (MIN LEVEL update beta with min, and node val with min)
                if current_obj.beta > from_left:  # update beta value
                    current_obj.beta = from_left
            # CHECK PRUNE?
            if current_obj.alpha >= current_obj.beta:  # CHECK PRUNE?
                current_obj.val = from_left  # HIGHEST available val
                return current_obj.val  # [PRUNE THE RIGHT SIDE]

            # for right side
            current_obj.right.alpha = current_obj.alpha  # left childs alpha set to similar as current_obj
            current_obj.right.beta = current_obj.beta  # left childs beta set to similar as current_obj
            from_right = self.alpha_beta_pruning(max_depth, current_obj.right, root, maximize_player)  # IMPORTANT

            if current_obj.depth % 2 == 0:  # max level (even) update alpha with max
                max_val = max(from_left, from_right)
                current_obj.val = max_val
            else:  # odd (MIN LEVEL update beta with min, and node val with min)
                min_val = min(from_left, from_right)
                current_obj.val = min_val

            if current_obj != root:  # root case handling is different
                return current_obj.val
            else:
                if root.val == self.players[maximize_player][2]:  # expects this player to be the winner
                    #print('root val is: ', root.val)
                    return maximize_player  # maximize e je she win korse
                else:
                    #print('root val is: ', root.val)
                    return abs(maximize_player - 1)  # other player winner


#####################  GAME STARTS HERE ##########################

#inp = open('','r')
game = MortalKombat()  # game initialized
starting_player = int(input("(TASK-1) Press ['0' for Scorpion] or ['1' for Sub-Zero]: ", ))
game.start_game(starting_player)
print()

###################################################################################################################################################

## TASK-2 ###
#############
class Node_t2:
    def __init__(self, left, right, depth):
        self.val = None
        self.left = left
        self.right = right
        self.depth = depth

class Pacman:
    def __init__(self, depth, leaf_lst, pointer=0):
        self.max_depth = depth
        self.leaf_lst = leaf_lst
        self.leaf_pointer = pointer  # initially at zero
        self.g_tree = self.crt_tree()
        self.cut_cost = None
        self.with_dark_path = None
        self.score = 0

    def bld_gameTree(self, obj, depth):  # for recursive call
        if depth == self.max_depth - 1:
            obj.left = self.leaf_lst[self.leaf_pointer]
            obj.right = self.leaf_lst[self.leaf_pointer+1]
            self.leaf_pointer += 2  # [0, 1] done now set it to 2
        else:
            new_depth = depth + 1
            obj.left = Node_t2(None, None, new_depth)  # setting left
            self.bld_gameTree(obj.left, obj.left.depth)  # go for left side
            obj.right = Node_t2(None, None, new_depth)  # setting right
            self.bld_gameTree(obj.right, obj.right.depth)  # go for right side
        return obj  # for returning the original root

    def crt_tree(self):
        root_depth = 0
        root = Node_t2(None, None, root_depth)  # returning this would have been enough
        set_tree = self.bld_gameTree(root, root_depth)  # avoiding risk
        return set_tree  # root of the game_tree

    def simulate(self, dark_using_cost):
        # get minmax wihtout using dark (NORMAL MINMAX)
        self.cut_cost = dark_using_cost

        without_dark_val = self.Not_Dark_minmax(self.g_tree, self.g_tree)  # (curr obj, root) WITHOUT DARK

        # reset the tree
        self.leaf_pointer = 0  # reset and set at zero
        self.g_tree = self.crt_tree()  # reset tree

        dark_val = self.Yes_Dark_minmax(self.g_tree, self.g_tree)

        # printing mechanism here
        self.score = max(without_dark_val[0], dark_val[0])
        if self.score == without_dark_val[0]:
            print(f"The new minmax value is {self.score}. Pacman does not use dark magic")  # without dark path chosen
        else:
            if self.with_dark_path == -1:
                path = 'left'
            else:
                path = 'right'
            print(f"The new minmax value is {self.score}. Pacman goes {path} and uses dark magic")   # with dark path chosen

    def Not_Dark_minmax(self, current_obj, root):
        if current_obj.depth == self.max_depth - 1:  # BASE CASE
            # if depth is even >> Max level
            max_val = max(current_obj.left, current_obj.right)
            current_obj.val = max_val  # update this nodes value with max val as in MAX level
            return current_obj.val  # imp
        else:
            from_left = self.Not_Dark_minmax(current_obj.left, root)  # IMPORTANT
            from_right = self.Not_Dark_minmax(current_obj.right, root)  # IMPORTANT

            if current_obj.depth == self.max_depth - 2:  # min level  (level 1)
                min_val = min(from_left, from_right) # BEST FOR GHOST, WORST POSSIBLE FOR PACMAN
                current_obj.val = min_val
                return current_obj.val

            if current_obj.depth == 0 : # and current_obj == root (root) MAX LEVEL
                max_val = max(from_left, from_right)  # BEST FOR PACMAN
                current_obj.val = max_val
                return current_obj.val, 0  # not used dark

    def Yes_Dark_minmax(self, current_obj, root):
        if current_obj.depth == self.max_depth - 1:  # BASE CASE
            # if depth is even >> Max level
            max_val = max(current_obj.left, current_obj.right)
            current_obj.val = max_val  # update this nodes value with max val as in MAX level
            return current_obj.val  # imp
        else:
            from_left = self.Yes_Dark_minmax(current_obj.left, root)  # IMPORTANT
            from_right = self.Yes_Dark_minmax(current_obj.right, root)  # IMPORTANT

            if current_obj.depth == self.max_depth - 2:  # min level  (level 1)
                worst_is_max = max(from_left, from_right)  # FORCING GHOST TO CHOOSE WORST FOR HIM AND BEST FOR PACMAN
                current_obj.val = worst_is_max
                return current_obj.val

            if current_obj.depth == 0:  # and current_obj == root (root) MAX LEVEL
                max_val = max(from_left, from_right)  # BEST FOR PACMAN

                if current_obj.left.val == max_val:
                    self.with_dark_path = -1  # chose left path
                else:
                    self.with_dark_path = 1  # chose right path
                current_obj.val = max_val - self.cut_cost  # DARK USING COST SUBTRACTED
                return current_obj.val, 1  # not used dark

##########################   CODE STARTS HERE   ####################################

inp_task2 = int(input('(TASK-2)Please enter a Number: '))

#inp = 2
max_depth = 3
leaf_values = [3, 6, 2, 3, 7, 1, 2, 0]  # leaf node values
game_pacman = Pacman(max_depth, leaf_values)
game_pacman.simulate(inp_task2)
