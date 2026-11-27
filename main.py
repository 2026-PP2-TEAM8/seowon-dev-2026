
import tkinter as tk
from tkinter import messagebox
from datetime import date
from report import *
from dday import *

my_subs = Subscriptions()

def add_subscription():
    name = entry_name.get()
    price_str = entry_price.get()
    day_str = entry_day.get()
    cat_num = category_var.get()

    if name == "" or price_str == "" or day_str == "":
        messagebox.showwarning("입력 오류", "모든 항목을 입력해주세요!")
        return

    try:
        price = int(price_str)
        day = int(day_str)
        if day < 1 or day > 28:
            # 2월 등 짧은 달에서 날짜 에러가 나는 걸 막기 위해 간단히 1~28일로 제한
            messagebox.showwarning("날짜 오류", "결제일은 1~28 사이의 숫자로 입력해주세요.")
            return
    except ValueError:
        messagebox.showerror("입력 오류", "가격과 결제일은 숫자만 입력해야 합니다.")
        return

    my_subs.add_register(name, price, day, cat_num)

    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_day.delete(0, tk.END)

    update_screen()

def update_screen():
    # 1) D-day 계산을 위해 클래스 데이터를 딕셔너리 리스트로 변환 (두 파일 연결 부분!)
    dict_list = []
    for sub in my_subs.sub_list:
        dict_list.append({"name": sub.name, "price": sub.price, "pay_day": sub.day})

    # D-day 순으로 정렬 및 3일 이내 임박 항목 추출
    sorted_subs = sort_by_dday(dict_list)
    imminent_subs = filter_imminent(sorted_subs, days=3)

    # 2) 리스트박스 업데이트
    listbox_subs.delete(0, tk.END)
    for dday, name, price in sorted_subs:
        day_text = "D-DAY!" if dday == 0 else f"D-{dday}"
        listbox_subs.insert(tk.END, f"[{day_text}] {name} - {price:,}원")

    # 3) 임박 알림 업데이트
    if len(imminent_subs) > 0:
        alert_names = [f"{item[1]}(D-{item[0]})" for item in imminent_subs]
        label_alert.config(text="3일 이내 결제 임박: " + ", ".join(alert_names), fg="red")
    else:
        label_alert.config(text="3일 이내 결제 임박 항목이 없습니다.", fg="green")

    # 4) 총 지출 및 카테고리별 리포트 업데이트
    total = total_sum(my_subs)
    cat_price = category_sum(my_subs)
    cat_pct = cal_percent(cat_price)

    report_text = f"이번 달 총 지출: {total:,}원\n\n[카테고리별 지출 비중]\n"
    for cat in cat_price:
        report_text += f"- {cat}: {cat_price[cat]:,}원 ({cat_pct[cat]:.1f}%)\n"

    label_report.config(text=report_text)

# ==========================================
# 4. tkinter 화면 구성 (위젯 배치)
# ==========================================
window = tk.Tk()
window.title("내 구독 관리 프로그램")
window.geometry("420x580")

# --- [영역 1] 구독 추가 입력칸 ---
frame_input = tk.LabelFrame(window, text="새 구독 추가", padx=10, pady=10)
frame_input.pack(fill="x", padx=15, pady=10)

tk.Label(frame_input, text="서비스명:").grid(row=0, column=0, sticky="w", pady=3)
entry_name = tk.Entry(frame_input, width=25)
entry_name.grid(row=0, column=1, pady=3)

tk.Label(frame_input, text="가격(원):").grid(row=1, column=0, sticky="w", pady=3)
entry_price = tk.Entry(frame_input, width=25)
entry_price.grid(row=1, column=1, pady=3)

tk.Label(frame_input, text="결제일(1~28):").grid(row=2, column=0, sticky="w", pady=3)
entry_day = tk.Entry(frame_input, width=25)
entry_day.grid(row=2, column=1, pady=3)

# 카테고리 선택 (라디오 버튼)
tk.Label(frame_input, text="카테고리:").grid(row=3, column=0, sticky="w", pady=5)
frame_radio = tk.Frame(frame_input)
frame_radio.grid(row=3, column=1, sticky="w")

category_var = tk.IntVar(value=1)  # 기본값 1번(여가)
for num, cat_name in Subscriptions.keymaping.items():
    tk.Radiobutton(frame_radio, text=cat_name, variable=category_var, value=num).pack(side="left")

btn_add = tk.Button(frame_input, text="구독 추가하기", command=add_subscription, bg="#4CAF50", fg="white")
btn_add.grid(row=4, column=0, columnspan=2, sticky="we", pady=8)

# --- [영역 2] D-day 목록 및 임박 알림 ---
frame_list = tk.LabelFrame(window, text="결제일 임박 순 목록", padx=10, pady=10)
frame_list.pack(fill="x", padx=15, pady=5)

label_alert = tk.Label(frame_list, text="구독을 추가해 보세요!", fg="gray")
label_alert.pack(anchor="w", pady=(0, 5))

listbox_subs = tk.Listbox(frame_list, height=6)
listbox_subs.pack(fill="x")

# --- [영역 3] 지출 리포트 ---
frame_report = tk.LabelFrame(window, text="월간 지출 리포트", padx=10, pady=10)
frame_report.pack(fill="both", expand=True, padx=15, pady=10)

label_report = tk.Label(frame_report, text="이번 달 총 지출: 0원", justify="left", anchor="nw")
label_report.pack(fill="both", expand=True)

# 프로그램 실행
window.mainloop()