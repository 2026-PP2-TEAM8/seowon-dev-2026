import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from report import *
from store import *
from dday import *

def start_store(my_sub) :
    for sub in my_sub.sub_list :
        sub_tree.insert("", tk.END, values=(sub.name, f"{sub.price:,}", sub.day, sub.category, f"{calc_dday(sub.day)}일"))

my_sub = reading_data()

def on_add_click():

    try :
        warning_message = ""

        name = entry_name.get().strip()
        if name == "" : warning_message += "- 이름이 비어있습니다.\n"
        price = int(entry_price.get().strip())
        if price < 0 : warning_message += "- 가격은 음수일 수 없습니다.\n"
        day = int(entry_day.get().strip())
        if day <= 0 or day >= 29 : warning_message += "- 결제일자는 1일부터 28일까지 등록 가능합니다."
        cat = category_var.get()

        if warning_message == "" :
                
                my_sub.add_register(name, price, day, cat)

                sub_tree.insert("", tk.END, values=(name, f"{price:,}", day, my_sub.keymaping[cat], f"{calc_dday(day)}일"))
                store_data([name, str(price), str(day), my_sub.keymaping[cat]])

                if calc_dday(calc_dday(day)) <= 3 :
                    imminent_label = tk.Label(imminent_frame, text=f"{sub.name} - {sub.price}원 ({calc_dday(sub.day)}일)", justify="left", anchor="nw", fg="red")
                    imminent_label.pack(fill="both", expand=True)

                entry_name.delete(0, tk.END)
                entry_price.delete(0, tk.END)
                entry_day.delete(0, tk.END)

                update_bottom()

        else :
            messagebox.showwarning("InputWarning", warning_message)

    except (ValueError, TypeError) :
        messagebox.showerror("TypeError", "입력값이 잘못됐습니다.")

def on_delete_click():
    selected = sub_tree.selection()

    if len(selected) != 0 :
        idx = sub_tree.index(selected[0])
        sub_tree.delete(selected[0])
        my_sub.sub_list.pop(idx)

        store_datas(my_sub)
        update_bottom()

        messagebox.showinfo("Delete_compete", "삭제가 완료되었습니다.")

    else : 
        messagebox.showwarning("null_warning", "선택된 데이터가 없습니다.")

def on_sort_dday_click():
    my_sub.sub_list.sort(key=lambda sub: calc_dday(sub.day))
    sub_tree.delete(*sub_tree.get_children())
    start_store(my_sub)

def update_bottom():
    total = my_sub.total_sum()
    cat_prices = category_sum(my_sub)
    cat_percents = cat_percent(cat_prices)

    report_text = f"이번 달 총 지출: {total:,}원\n\n"
    for cat in cat_prices:
        price = cat_prices[cat]
        percent = cat_percents[cat]
        report_text += f"• {cat}: {price:,}원 ({percent:.1f}%)\n"

    report_label.config(text=report_text)

    imminent_text = ""
    for sub in my_sub.sub_list:
        d_day = calc_dday(sub.day)
        if d_day <= 5:
            imminent_text += f"- {sub.name} - {sub.price:,}원 ({d_day}일)\n"

    if imminent_text == "":
        imminent_text = "5일 이내 결제 예정인 구독이 없습니다."

    imminent_label.config(text=imminent_text)


# ================= 메인 창 설정 =================
window = tk.Tk()
window.title("구독 관리 프로그램")
window.geometry("620x550")


# ================= 1. 상단: 새 구독 입력 영역 =================
input_frame = tk.LabelFrame(window, text="새 구독 추가", padx=10, pady=10)
input_frame.pack(fill="x", padx=15, pady=10)

# 첫 번째 줄: 서비스명, 가격, 결제일
tk.Label(input_frame, text="서비스명:").grid(row=0, column=0, padx=5, pady=5)
entry_name = tk.Entry(input_frame, width=15)
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(input_frame, text="가격(원):").grid(row=0, column=2, padx=5, pady=5)
entry_price = tk.Entry(input_frame, width=12)
entry_price.grid(row=0, column=3, padx=5, pady=5)

tk.Label(input_frame, text="결제일:").grid(row=0, column=4, padx=5, pady=5)
entry_day = tk.Entry(input_frame, width=6)
entry_day.grid(row=0, column=5, padx=5, pady=5)

# 두 번째 줄: 카테고리 선택 & 추가 버튼
tk.Label(input_frame, text="카테고리:").grid(row=1, column=0, padx=5, pady=5)
category_var = tk.IntVar(value=1)

radio_frame = tk.Frame(input_frame)
radio_frame.grid(row=1, column=1, columnspan=4, sticky="w")

categories = [(1, "여가"), (2, "음악"), (3, "쇼핑"), (4, "생산성"), (5, "기타")]
for num, text in categories:
    tk.Radiobutton(radio_frame, text=text, variable=category_var, value=num).pack(side="left", padx=4)

btn_add = tk.Button(input_frame, text="추가하기", command=on_add_click, bg="#4CAF50", fg="white")
btn_add.grid(row=1, column=5, padx=5, pady=5)


# ================= 2. 중단: 구독 목록 영역 (Treeview 표 버전) =================
list_frame = tk.LabelFrame(window, text="내 구독 목록", padx=10, pady=10)
list_frame.pack(fill="both", expand=True, padx=15, pady=5)

# 1) 표의 열(Column) 이름 정하기
columns = ("name", "price", "day", "category", "dday")
sub_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=8)

# 2) 표 맨 윗줄(제목) 텍스트 설정
sub_tree.heading("name", text="서비스명")
sub_tree.heading("price", text="가격(단위 : 원)")
sub_tree.heading("day", text="결제일(단위 : 일)")
sub_tree.heading("category", text="카테고리")
sub_tree.heading("dday", text="D-day")

# 3) 각 칸의 너비와 글자 정렬 설정
sub_tree.column("name", width=180, anchor="center")
sub_tree.column("price", width=120, anchor="e")
sub_tree.column("day", width=100, anchor="center")
sub_tree.column("category", width=100, anchor="center")
sub_tree.column("dday", width=80, anchor="center")

sub_tree.pack(fill="both", expand=True)

# 아래 버튼 프레임은 기존과 동일
btn_frame = tk.Frame(list_frame)
btn_frame.pack(fill="x", pady=5)

btn_delete = tk.Button(btn_frame, text="선택 삭제", command=on_delete_click)
btn_delete.pack(side="left", padx=5)

btn_dday = tk.Button(btn_frame, text="D-Day 순으로 보기", command=on_sort_dday_click)
btn_dday.pack(side="left", padx=5)


# ================= 3. 하단: 리포트 & 알림 영역 =================
bottom_frame = tk.Frame(window)
bottom_frame.pack(fill="x", padx=15, pady=10)

# 왼쪽: 지출 리포트
report_frame = tk.LabelFrame(bottom_frame, text="지출 리포트", padx=10, pady=10)
report_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

report_label = tk.Label(report_frame, text="", justify="left", anchor="nw")
report_label.pack(fill="both", expand=True)

# 오른쪽: 결제 임박 알림
imminent_frame = tk.LabelFrame(bottom_frame, text="결제 임박 알림", padx=10, pady=10)
imminent_frame.pack(side="right", fill="both", expand=True, padx=(5, 0))

imminent_label = tk.Label(imminent_frame, text="", justify="left", anchor="nw", fg="red")
imminent_label.pack(fill="both", expand=True)

start_store(my_sub)
update_bottom()

# ================= 프로그램 실행 =================
window.mainloop()