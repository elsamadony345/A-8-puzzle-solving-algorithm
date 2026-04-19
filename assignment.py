import heapq 
organized_board = [1 , 2 , 3, 4 ,5 ,6 ,7 , 8 ,0 ]

#misarranged_board = [1 ,2 , 5 ,8 , 7 , 0 , 3 , 4 ,6]
#misarranged_board = [2, 1, 5, 8, 7, 0, 3, 4, 6]
misarranged_board = [1 ,2 , 3 , 4, 5 ,6 , 7 , 0 , 8]


class Board_state : 
    board_arrangement = []
    direction_of_motion = "don't move"
    parent :Board_state
    g_cost = 0 
    def __init__(self, current_board_arrangement , parent , g_cost): #constructor function
        self.board_arrangement = current_board_arrangement 
        self.parent = parent 
        self.g_cost = g_cost
    def  calculate_heuristic(self):# calculating heuristic function (for every board)
        weighted_board = {k  : abs(self.board_arrangement.index(k)//3 - organized_board.index(k)//3)+ abs(self.board_arrangement.index(k)%3 - organized_board.index(k) % 3) for k in self.board_arrangement if k > 0}
        total_moves = 0 
        for x in weighted_board.values(): 
            total_moves += x 
        return total_moves

fringe = []
entry_id = 0 # for the priority queue not to crash in similar weights
visited_boards = set()
initial_board = Board_state(misarranged_board , None , 0) 
heapq.heappush(fringe , (0 , entry_id ,initial_board))

while(True) :
    
    if(initial_board.board_arrangement == organized_board):
        print("the solution steps are : \n")
        correct_moves = []
        while(initial_board.parent != None):
            correct_moves.append(initial_board.direction_of_motion)
            initial_board = initial_board.parent 
        correct_moves.reverse()
        print(correct_moves)

        break
    pass
    if fringe :
        current_score ,current_id , initial_board = heapq.heappop(fringe)
    else : 
        print("sorry , but the given board is unsolvable , don't worry 50% of board are );")
        break
    
    if(tuple(initial_board.board_arrangement) in visited_boards):
        continue
    empty_space_position = initial_board.board_arrangement.index(0)
    if(empty_space_position >= 3):
        moving_upward_board = Board_state(initial_board.board_arrangement.copy(), initial_board , initial_board.g_cost + 1)
        moving_upward_board.direction_of_motion = "up"
        old_empty_space_position_value = moving_upward_board.board_arrangement[empty_space_position - 3]
        moving_upward_board.board_arrangement[empty_space_position - 3] = 0 
        moving_upward_board.board_arrangement[empty_space_position] = old_empty_space_position_value
        heapq.heappush(fringe , (moving_upward_board.calculate_heuristic() + moving_upward_board.g_cost , entry_id , moving_upward_board))
        entry_id += 1
    if(empty_space_position <= 5):
        moving_downward_board = Board_state(initial_board.board_arrangement.copy() , initial_board ,initial_board.g_cost + 1)
        moving_downward_board.direction_of_motion = "down"
        old_empty_space_position_value = moving_downward_board.board_arrangement[empty_space_position  + 3 ]
        moving_downward_board.board_arrangement[empty_space_position  + 3] = 0
        moving_downward_board.board_arrangement[empty_space_position] = old_empty_space_position_value
        heapq.heappush(fringe , (moving_downward_board.calculate_heuristic() + moving_downward_board.g_cost  , entry_id , moving_downward_board))
        entry_id += 1
    if(empty_space_position  not in (0 , 3, 6)):
        moving_left_board = Board_state(initial_board.board_arrangement.copy() ,initial_board ,initial_board.g_cost + 1)
        moving_left_board.direction_of_motion = "left"
        old_empty_space_position_value = moving_left_board.board_arrangement[empty_space_position  -1 ]
        moving_left_board.board_arrangement[empty_space_position  -1] = 0
        moving_left_board.board_arrangement[empty_space_position] = old_empty_space_position_value
        heapq.heappush(fringe , (moving_left_board.calculate_heuristic() + moving_left_board.g_cost  , entry_id , moving_left_board))
        entry_id += 1
    if(empty_space_position  not in (2, 5 ,8)):
        moving_right_board = Board_state(initial_board.board_arrangement.copy() , initial_board ,initial_board.g_cost + 1)
        moving_right_board.direction_of_motion = "right"
        old_empty_space_position_value = moving_right_board.board_arrangement[empty_space_position  + 1 ]
        moving_right_board.board_arrangement[empty_space_position  + 1] = 0
        moving_right_board.board_arrangement[empty_space_position] = old_empty_space_position_value
        heapq.heappush(fringe , (moving_right_board.calculate_heuristic() + moving_right_board.g_cost , entry_id , moving_right_board))
    entry_id += 1
    frozen_board = tuple(initial_board.board_arrangement)
    visited_boards.add(frozen_board)
   

