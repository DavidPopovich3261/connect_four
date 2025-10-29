

def in_bounds(board: list[list[str]], col: int) -> bool:
    if len(board[0])>=col:
        return True
    return False

# def has_winner_from(board: list[list[str]], row: int, col: int) :
#     for p in ('x','o'):
#         for i in range(len(board)):
#             if ('x'*4) in str(board[i]):
#                 return True
#             c=0
#             for j in range(len(board[0])):
#                 if board[i][j]=='x':
#                     c+=1
#                 else:
#                     c=0
#             if c>=4:
#                 return True

def has_winner_from(board: list[list[str]], row: int, col: int,mark):
    c=0
    d=[[-1,1],[0,1],[1,0],[1,1]]
    for i  in range(len(d)):
        while True:
            if board[row][col]==mark:
                c+=1
                row+=d[i][0]
                col+=d[i][1]
            else:
                while True:
                    if board[row][col] == mark:
                        c += 1
                        row -= d[i][0]
                        col -= d[i][1]
                    else:
                        break
                break
            if c==4:
                return True

    return False






def has_winner(board: list[list[str]]) -> bool:
    pass

def is_full(board: list[list[str]]) -> bool:
    pass

def game_over(board: list[list[str]]) -> tuple[bool, str | None]:
    pass


