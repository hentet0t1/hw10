# 第 4 題：清理素材點擊資料並產生排名

def select_clicks(raw_clicks, min_clicks=10):
    """清理點擊資料並篩選合格項目，回傳 (numbers, qualified)。"""
    stripped = map(lambda text: text.strip(), raw_clicks)  # 去掉頭尾空白
    non_empty = filter(None, stripped)                     # 刪掉空字串（"0" 不是空字串，會保留）
    numbers = list(map(int, non_empty))                    # 轉成整數並保存
    qualified = list(filter(lambda x: x >= min_clicks, numbers))  # 大於或等於門檻
    return (numbers, qualified)


# ---------- 共同設定：讀取學號 ----------
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# ---------- 用學號建立資料 ----------
raw_clicks = [str(10 + a), "0", "", " " + str(5 + b) + " ",
              "   ", str(15 + c), str(5 + b)]
min_clicks = 5 + b

# ---------- 使用自己的門檻 ----------
numbers, qualified = select_clicks(raw_clicks, min_clicks)

print(f"學號：{student_id}")
print(f"點擊門檻：{min_clicks}")
print(f"清理結果：{numbers}")
print(f"合格結果：{qualified}")
print(f"合格筆數：{len(qualified)}")
print(f"合格合計：{sum(qualified)}")

# ---------- 排名（函式外排序） ----------
for rank, value in enumerate(sorted(qualified, reverse=True), start=1):
    print(f"第{rank}名：{value}次")

# ---------- 門檻 100 測試 ----------
_, qualified_100 = select_clicks(raw_clicks, 100)
print(f"門檻100合格結果：{qualified_100}")
print(f"門檻100合格筆數：{len(qualified_100)}")
print(f"門檻100合格合計：{sum(qualified_100)}")
if len(qualified_100) == 0:
    print("無符合門檻的素材")
