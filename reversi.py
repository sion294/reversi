import os

# 最初のおける状態を作る
def create_board():
    board = [['.' for _ in range(8)] for _ in range(8)]
    # 真ん中の4つを配置
    board[3][3], board[4][4] = 'W', 'W'
    board[3][4], board[4][3] = 'B', 'B'
    return board

# 画面にオセロ盤を表示する
def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear') # 画面をきれいにする
    print("  0 1 2 3 4 5 6 7")
    for i, row in enumerate(board):
        print(f"{i} {' '.join(row)}")
    print()

# 調べる8つの方向
DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

# ここに置いたとき、ひっくり返せる相手のコマを探す
def get_flipped_pieces(board, row, col, player):
    if board[row][col] != '.':
        return [] # すでにコマがある場所は無理
    
    opponent = 'W' if player == 'B' else 'B'
    flipped = []
    
    # 8方向を順番に見ていく
    for dr, dc in DIRECTIONS:
        r, c = row + dr, col + dc
        temp_flipped = []
        
        # 相手のコマが続く限り進む
        while 0 <= r < 8 and 0 <= c < 8 and board[r][c] == opponent:
            temp_flipped.append((r, c))
            r += dr
            c += dc
            
        # 進んだ先に自分のコマがあれば挟めている
        if 0 <= r < 8 and 0 <= c < 8 and board[r][c] == player:
            flipped.extend(temp_flipped)
            
    return flipped

# 今のプレイヤーが置ける場所
def get_valid_moves(board, player):
    valid_moves = {}
    for r in range(8):
        for c in range(8):
            flipped = get_flipped_pieces(board, r, c, player)
            if flipped:
                valid_moves[(r, c)] = flipped
    return valid_moves

# メインのゲーム進行
def main():
    board = create_board()
    current_player = 'B' # 黒からスタート
    
    while True:
        print_board(board)
        valid_moves = get_valid_moves(board, current_player)
        
        # 置ける場所がないならパス
        if not valid_moves:
            next_player = 'W' if current_player == 'B' else 'B'
            if not get_valid_moves(board, next_player):
                # 両方置けなくなったら終わり
                break
            print(f"プレイヤー {current_player} は置けないのでパスします。")
            current_player = next_player
            input("Enterキーを押して交代...")
            continue
            
        print(f"プレイヤー {current_player} の番です。")
        print("置ける場所:", ", ".join([f"({r},{c})" for r, c in valid_moves.keys()]))
        
        # 入力を受け付ける
        try:
            move_str = input("置く場所を『行 列』で入力してください (例: 3 2): ")
            r, c = map(int, move_str.split())
            if (r, c) not in valid_moves:
                print("そこには置けません！")
                input("Enterキーを押してやり直し...")
                continue
        except:
            print("入力が正しくないです。『3 2』みたいにスペースを開けて数字を入れてね。")
            input("Enterキーを押してやり直し...")
            continue
            
        # コマを置いてひっくり返す
        board[r][c] = current_player
        for flip_r, flip_c in valid_moves[(r, c)]:
            board[flip_r][flip_c] = current_player
            
        # 交代
        current_player = 'W' if current_player == 'B' else 'B'
        
    # 結果発表
    print_board(board)
    b_count = sum(row.count('B') for row in board)
    w_count = sum(row.count('W') for row in board)
    print("=== ゲーム終了 ===")
    print(f"黒 (B): {b_count}個 / 白 (W): {w_count}個")
    if b_count > w_count:
        print("黒の勝ち！")
    elif w_count > b_count:
        print("白の勝ち！")
    else:
        print("引き分け！")

if __name__ == "__main__":
    main()
