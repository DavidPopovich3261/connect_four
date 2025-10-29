from c4 import ai,board,io,rules


def play(cols: int = 7, rows: int = 6, ai: str = "heuristic", player_starts: bool = True, one_based_cols: bool = True) -> None:
    pass



s=board.create_board()
board.drop_disc(s,5,'#')

board.drop_disc(s,5,'@')
# for i in s :
#     print(i)
print(rules.has_winner_from(s,-1,5,'#'))