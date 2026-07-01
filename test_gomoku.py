"""
五子棋胜利判定逻辑测试
测试四方向：水平、垂直、正对角线、反对角线
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

SIZE = 19

def check_win(board, r, c, player):
    """与 index.html 中 checkWin 完全一致的逻辑"""
    dirs = [(0,1), (1,0), (1,1), (1,-1)]
    for dr, dc in dirs:
        line = [(r, c)]
        for i in range(1, 5):
            nr, nc = r + dr * i, c + dc * i
            if 0 <= nr < SIZE and 0 <= nc < SIZE and board[nr][nc] == player:
                line.append((nr, nc))
            else:
                break
        for i in range(1, 5):
            nr, nc = r - dr * i, c - dc * i
            if 0 <= nr < SIZE and 0 <= nc < SIZE and board[nr][nc] == player:
                line.insert(0, (nr, nc))
            else:
                break
        if len(line) >= 5:
            return line[:5]
    return None

def new_board():
    return [[0]*SIZE for _ in range(SIZE)]

passed = 0
failed = 0

def test(name, condition):
    global passed, failed
    if condition:
        print(f"  ✅ {name}")
        passed += 1
    else:
        print(f"  ❌ {name}")
        failed += 1

print("=== 五子棋胜利判定测试 ===\n")

# 测试1：水平五连
print("测试1: 水平方向五子连珠")
b = new_board()
for c in range(5):
    b[9][c] = 1  # 黑棋水平5连
result = check_win(b, 9, 2, 1)
test("水平方向应判定黑棋胜利", result is not None)
test("胜利连线长度为5", result is not None and len(result) == 5)

# 测试2：垂直五连
print("\n测试2: 垂直方向五子连珠")
b = new_board()
for r in range(5):
    b[r][9] = 2  # 白棋垂直5连
result = check_win(b, 2, 9, 2)
test("垂直方向应判定白棋胜利", result is not None)
test("胜利连线长度为5", result is not None and len(result) == 5)

# 测试3：正对角线五连（左上到右下）
print("\n测试3: 正对角线方向五子连珠")
b = new_board()
for i in range(5):
    b[5+i][5+i] = 1  # 黑棋正对角线5连
result = check_win(b, 7, 7, 1)
test("正对角线应判定黑棋胜利", result is not None)

# 测试4：反对角线五连（右上到左下）
print("\n测试4: 反对角线方向五子连珠")
b = new_board()
for i in range(5):
    b[i][18-i] = 2  # 白棋反对角线5连
result = check_win(b, 2, 16, 2)
test("反对角线应判定白棋胜利", result is not None)

# 测试5：四子不胜利
print("\n测试5: 四子连珠不判定胜利")
b = new_board()
for c in range(4):
    b[9][c] = 1
result = check_win(b, 9, 0, 1)
test("四子连珠不应判定胜利", result is None)

# 测试6：六子连珠（5子以上）
print("\n测试6: 六子连珠应判定胜利")
b = new_board()
for c in range(6):
    b[9][c] = 1
result = check_win(b, 9, 2, 1)
test("六子连珠应判定胜利", result is not None)
test("胜利连线截取前5个", result is not None and len(result) == 5)

# 测试7：空棋盘不胜利
print("\n测试7: 空棋盘不判定胜利")
b = new_board()
result = check_win(b, 9, 9, 1)
test("空棋盘不应判定胜利", result is None)

# 测试8：断开的五子不胜利
print("\n测试8: 断开的棋子不判定胜利")
b = new_board()
b[9][0] = 1
b[9][1] = 1
b[9][2] = 1
b[9][3] = 0  # 断开
b[9][4] = 1
b[9][5] = 1
result = check_win(b, 9, 0, 1)
test("断开的五子不应判定胜利", result is None)

# 测试9：边界条件 - 棋盘角落
print("\n测试9: 棋盘角落五子连珠")
b = new_board()
for i in range(5):
    b[0][i] = 2  # 角落水平5连
result = check_win(b, 0, 2, 2)
test("左上角水平五连应判定胜利", result is not None)

# 测试10：边界条件 - 右下角
print("\n测试10: 右下角五子连珠")
b = new_board()
for i in range(5):
    b[SIZE-1][SIZE-1-i] = 1  # 右下角水平5连
result = check_win(b, SIZE-1, SIZE-3, 1)
test("右下角水平五连应判定胜利", result is not None)

# 测试11：不同颜色不混合
print("\n测试11: 不同颜色棋子不混合判定")
b = new_board()
b[9][0] = 1
b[9][1] = 1
b[9][2] = 1
b[9][3] = 1
b[9][4] = 2  # 白子打断
result = check_win(b, 9, 0, 1)
test("被异色打断不应判定胜利", result is None)

# 测试12：局部3子不触发胜利
print("\n测试12: 局部3子连珠不触发胜利")
b = new_board()
b[9][8] = 1
b[9][9] = 1
b[9][10] = 1
b[9][11] = 0
result = check_win(b, 9, 9, 1)
test("3子连珠不应判定胜利", result is None)

# 测试13：中间落子触发双向连线
print("\n测试13: 中间落子触发五连（两端各2子+中间1子）")
b = new_board()
b[9][7] = 2
b[9][8] = 2
b[9][10] = 2
b[9][11] = 2
b[9][9] = 2  # 中间落子，形成5连
result = check_win(b, 9, 9, 2)
test("中间落子应判定白棋胜利", result is not None)
test("连线包含5个点", result is not None and len(result) == 5)

print(f"\n=== 测试结果 ===")
print(f"通过: {passed} / {passed + failed}")
print(f"失败: {failed}")
if failed == 0:
    print("🎉 全部测试通过！")
else:
    print("⚠️ 存在失败测试，请检查")
