import copy

class MyPlayer():
    '''My program works on the minimax principle''' 

    # V tomto programu jsem použil metody poskytnuté k tomuto úkolu pro testování
    # ze souboru game_board.py tyto metody jsem trochu upravil pro svůj program. 
    # Použité metody jsou: 
    # play_move(self,move,players_color,board):
    # confirm_direction(self,move,dx,dy,players_color,board):
    # change_stones_in_direction(self,move,dx,dy,players_color,board):

    # Funkce na inicializaci proměných
    def __init__(self, my_color,opponent_color, board_size=8):
        self.name = 'kunclma3' # my username
        self.my_color = my_color # barva mého hráče 
        self.opponent_color = opponent_color # 
        self.board_size = board_size # velikost hrací plochy
        self.empty_color = -1 # označení prázdného políčka

    # Metoda pro hletaní tahu s nejlepším možným výsledkem pro hráče pomocí dané strategie
    # a algoritmu minimax
    def move(self,board):
        depth = 2 # nastavená hloubka prohledání
        max_move,_ = self.max(depth,board) # volání metody pro nalezení nejlepšího tahu

        return max_move

    # Metoda pro nalezení nejlepší strategie podle které bude fungovat algoritmus minimax
    def score(self, board):
        actual_score = 0 #resetování hledané hodnoty pro určení nejlepší strategie

        # Hledání strategie
        for i in range(self.board_size):
            for j in range(self.board_size):
                if board[i][j] == self.opponent_color:
                    actual_score -= 1 
                elif board[i][j] == self.my_color:
                    actual_score += 1
        
        # Upřednostnění rohového políčka před ostatními na velikostech pole 6,8,10
        # a aby políčka na diagonále před rohovými nebral pro velikosti pole 6,8,10
        if self.board_size == 6:
            if self.my_color == board[0][0] or self.my_color == board[5][5] or self.my_color == board[5][0] or self.my_color == board[0][5]: 
                actual_score *= 2
            else:
                actual_score *= (-2)

            if self.my_color == board[1][1] or self.my_color == board[1][4] or self.my_color == board[4][1] or self.my_color == board[4][4]:
                actual_score *= 1
            else:
                actual_score *= 2


        if self.board_size == 8:
            if self.my_color == board[0][0] or self.my_color == board[7][7] or self.my_color == board[7][0] or self.my_color == board[0][7]:
                actual_score *= 2
            else:
                actual_score *= (-2)

            if self.my_color == board[1][1] or self.my_color == board[1][6] or self.my_color == board[6][1] or self.my_color == board[6][6]:
                actual_score *= 1
            else:
                actual_score *= 2


        if self.board_size == 10: 
            if self.my_color == board[0][0] or self.my_color == board[9][9] or self.my_color == board[0][9] or self.my_color == board[9][0]:
                actual_score *= 2
            else:
                actual_score *= (-2)

            if self.my_color == board[1][1] or self.my_color == board[1][8] or self.my_color == board[8][1] or self.my_color == board[8][8]:
                actual_score *= 1
            else:
                actual_score *= 2

        return actual_score

    # Minimalizující funkce pro nalezení nejnižší hodnoty
    def min(self,depth, board):
        all_move = self.get_all_valid_moves(board) # nalezení všech dostupných tahů 
        
        # Podmínka pro to když už nebude možné zahrát žádný další tah 
        if all_move == None:
            end_score = self.score(board) # 
            
            # Rozhodnotí pro toho, kdo vyhrál
            if end_score > 0:  
                return None,10*(self.board_size*self.board_size) 
            if end_score == 0:
                return None,0

            return None,-10*(self.board_size*self.board_size)             

        # Ukončovací podmínka rekurze v hloubce nula        
        if depth == 0:
            return None,self.score(board)
        
        # Nastavení nějaké počáteční hodnoty
        best_move = all_move[0]
        x,y = best_move 

        # Rekurzivní zanoření do nižší hloubky k maximalizujícímu hráči 
        board_tmp = copy.deepcopy(board)
        self.play_move([x,y],self.opponent_color, board_tmp)
        _,best_score = self.max(depth-1,board_tmp)

        # Prohledání všech možností a nalezení nejhorší hodnoty v nižší hloubce
        for move in all_move:
            x,y = move
            board_tmp = copy.deepcopy(board)
            self.play_move([x,y],self.opponent_color, board_tmp)
            _,max_score = self.max(depth-1,board_tmp)
            
            # Nalezení nejhorší hodnoty podle strategie
            if max_score < best_score:
                best_move = move
                best_score = max_score # moje nejlepsi score
            
        return best_move,best_score
    
    # Maximalizující metoda hledající pro našeho hráče nejlepší hodnotu
    def max(self, depth, board):
        all_move = self.get_all_valid_moves(board) # nalezení všech dostupných tahů 
        
        # Podmínka pro to když už nebude možné zahrát žádný další tah 
        if all_move == None:
            end_score = self.score(board)
            if end_score > 0:  
                return None,10*(self.board_size*self.board_size)
            if end_score == 0:
                return None,0

            return None,-10*(self.board_size*self.board_size)

        # Ukončovací podmínka rekurze v hloubce nula
        if depth == 0:
            return None,self.score(board)
        
        # Nastavení nějaké počáteční hodnoty
        best_move = all_move[0]
        x,y = best_move

        # Rekurzivní zanoření do nižší hloubky k minimalizujícím hráči 
        board_tmp = copy.deepcopy(board)
        self.play_move([x,y],self.my_color, board_tmp)
        _,best_score = self.min(depth-1,board_tmp)
        
        # Prohledání všech možností a nalezení nejlepší hodnoty v nižší hloubce
        for move in all_move:
            x,y = move
            board_tmp = copy.deepcopy(board)
            self.play_move([x,y],self.my_color, board_tmp)
            _,min_score = self.min(depth-1,board_tmp)
            
            # Nalezení nejlepší hodnoty podle strategie
            if min_score > best_score:
                best_move = move
                best_score = min_score # moje nejlepsi score
            
        return best_move,best_score

    # Metoda pro odehrání tahů v minimaxu a přeměněný kamenů protivníka
    def play_move(self,move,players_color,board):
        '''
        :param move: position where the move is made [x,y]
        :param player: player that made the move
        '''

        board[move[0]][move[1]] = players_color
        dx = [-1,-1,-1,0,1,1,1,0]
        dy = [-1,0,1,1,1,0,-1,-1]
        for i in range(len(dx)):
            if self.confirm_direction(move,dx[i],dy[i],players_color,board):
                self.change_stones_in_direction(move,dx[i],dy[i],players_color,board)


    def confirm_direction(self,move,dx,dy,players_color,board):
        '''
        Looks into dirextion [dx,dy] to find if the move in this dirrection is correct.
        It means that first stone in the direction is oponents and last stone is players.
        :param move: position where the move is made [x,y]
        :param dx: x direction of the search
        :param dy: y direction of the search
        :param player: player that made the move
        :return: True if move in this direction is correct
        '''
        if players_color == self.my_color:
            opponents_color = self.opponent_color
        else:
            opponents_color = self.my_color

        posx = move[0]+dx
        posy = move[1]+dy
        if (posx>=0) and (posx<self.board_size) and (posy>=0) and (posy<self.board_size):
            if board[posx][posy] == opponents_color:
                while (posx>=0) and (posx<self.board_size) and (posy>=0) and (posy<self.board_size):
                    posx += dx
                    posy += dy
                    if (posx>=0) and (posx<self.board_size) and (posy>=0) and (posy<self.board_size):
                        if board[posx][posy] == self.empty_color:
                            return False
                        if board[posx][posy] == players_color:
                            return True
        return False

    # Metoda pro změnu kamenů ve všech směrech
    def change_stones_in_direction(self,move,dx,dy,players_color,board):
        posx = move[0]+dx
        posy = move[1]+dy
        while (not(board[posx][posy] == players_color)):
            board[posx][posy] = players_color
            posx += dx
            posy += dy

    # Ykontrolovat korektnost tahů
    def __is_correct_move(self, move, board):
        dx = [-1, -1, -1, 0, 1, 1, 1, 0]
        dy = [-1, 0, 1, 1, 1, 0, -1, -1]
        for i in range(len(dx)):
            if self.__confirm_direction(move, dx[i], dy[i], board)[0]:
                return True, 

        return False

    # Metoda pro potvrzení směrů a také vrací počet změněných kamenů 
    def __confirm_direction(self, move, dx, dy, board):
        posx = move[0]+dx
        posy = move[1]+dy
        opp_stones_inverted = 0
        if (posx >= 0) and (posx < self.board_size) and (posy >= 0) and (posy < self.board_size):
            if board[posx][posy] == self.opponent_color:
                opp_stones_inverted += 1
                while (posx >= 0) and (posx <= (self.board_size-1)) and (posy >= 0) and (posy <= (self.board_size-1)):
                    posx += dx
                    posy += dy
                    if (posx >= 0) and (posx < self.board_size) and (posy >= 0) and (posy < self.board_size):
                        if board[posx][posy] == -1:
                            return False, 0
                        if board[posx][posy] == self.my_color:
                            return True, opp_stones_inverted
                    opp_stones_inverted += 1

        return False, 0

    # Metoda která vrací všechny dostupné tahy jinak vrací None
    def get_all_valid_moves(self, board):
        valid_moves = []
        for x in range(self.board_size):
            for y in range(self.board_size):
                if (board[x][y] == -1) and self.__is_correct_move([x, y], board):
                    valid_moves.append( (x, y) )

        if len(valid_moves) <= 0:
            return None

        return valid_moves
    
