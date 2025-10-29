

def create_board(cols: int = 7, rows: int = 6) -> list[list[str]]:
    board=[]
    for i in range(rows):
        board.append([])
        for j in range(cols):
            board[i].append('*')
    return board


def column_is_full(board: list[list[str]], col: int) -> bool:
    for i in board:
        if i[col]=='*':
            return True
    return False



def drop_disc(board: list[list[str]], col: int, mark: str) -> tuple[int,int] | None:
    c=0
    for i in board[::-1]:
        c+=1
        if i[col]=='*':
            i[col]=mark
            return c,col

def legal_moves(board: list[list[str]]) -> list[int]:
    legal=[]
    for i in range(len(board[0])):
        flag=column_is_full(board,i)
        if flag :
            legal.append(i)
    return legal


def render(board: list[list[str]], one_based_cols: bool = True) -> str:
    pass

#
# s=create_board()
# drop_disc(s,5,'#')
#
# drop_disc(s,5,'@')
# for i in s :
#     print(i)