# 第 2 題：整理兩場電子報活動的個人優惠碼

def collect_codes(raw_codes, saved=None):
    """整理優惠碼：去空白、轉大寫、略過空字串、去除重複，回傳新的串列。"""
    if saved is None:
        result = []                   # 未傳入 saved：從新的空串列開始
    else:
        result = list(saved)          # 建立副本，不修改原本的 saved
    for code in raw_codes:
        code = code.strip().upper()
        if code == "":                # 空字串（含純空白）略過
            continue
        if code not in result:        # 相同優惠碼只保留第一次出現
            result.append(code)
    return result


# ---------- 共同設定：讀取學號 ----------
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

# ---------- 用學號末三碼建立資料（tail 為字串，保留開頭的 0） ----------
saved = ["BASE"]
raw_a = [" welcome" + tail + " ", "vip" + tail, "",
         "WELCOME" + tail, "   "]
raw_b = [" new" + tail + " ", " welcome" + tail + " "]

# ---------- 兩次呼叫都完成後再輸出 ----------
activity_a = collect_codes(raw_a, saved=saved)
activity_b = collect_codes(raw_b)

print(f"學號：{student_id}")
print(f"活動A：{activity_a}")
print(f"活動B：{activity_b}")
print(f"原始saved：{saved}")
print(f"原始raw_a：{raw_a}")

# ---------- 空資料測試 ----------
print(f"空資料：{collect_codes([])}")
