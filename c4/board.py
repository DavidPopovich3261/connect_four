

def create_board(cols: int = 7, rows: int = 6) -> list[list[str]]:
    matrix=[]
    for i in range(rows):
        matrix.append([])
        for j in range(cols):
            matrix[i].append('*')
    return matrix


def column_is_full(board: list[list[str]], col: int) -> bool:
    pass










def drop_disc(board: list[list[str]], col: int, mark: str) -> tuple[int,int] | None:
    pass

def legal_moves(board: list[list[str]]) -> list[int]:
    pass

def render(board: list[list[str]], one_based_cols: bool = True) -> str:
    pass


