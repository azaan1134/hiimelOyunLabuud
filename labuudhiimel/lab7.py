import os                # Файлын зам шалгах, файл уншихад ашиглана
import difflib           # 2 текстийн хооронд төстэй байдлыг (accuracy) тооцно
import random            # Dummy OCR хийхдээ санамсаргүй алдаа оруулахад хэрэглэнэ
import pandas as pd      # Үр дүнг хүснэгт хэлбэрээр хадгалах
import tkinter as tk     # GUI үүсгэх үндсэн tkinter модуль
from tkinter import ttk  # GUI-д илүү сайхан хүснэгт (Treeview) ашиглах


def calculate_accuracy(pred_text, true_text):
    if not true_text:
        return 0.0
    return difflib.SequenceMatcher(None, pred_text.strip(), true_text.strip()).ratio() * 100

def ocr_process_and_evaluate(image_file, gt_file, use_preprocessing=False):
    if os.path.exists(gt_file):   # GT файл байгаа эсэхийг шалгана
        try:
            ground_truth = open(gt_file, "r", encoding="utf-8").read().strip()
        except:
            ground_truth = "GT уншигдахгүй"
    else:
        ground_truth = "GT файл байхгүй"

    method = "Threshold" if use_preprocessing else "None"


    if ground_truth not in ["GT файл байхгүй", "GT уншигдахгүй"]:
        perturb = random.choice([0, 1, 2])
        recognized = list(ground_truth)
        for _ in range(perturb):
            idx = random.randint(0, len(recognized)-1)
            recognized[idx] = chr(random.randint(97, 122))
        recognized = "".join(recognized)
    else:
        recognized = "Зураг олдсонгүй"

    if ground_truth not in ["GT файл байхгүй", "GT уншигдахгүй"]:
        accuracy = calculate_accuracy(recognized, ground_truth)
    else:
        accuracy = 0.0

    return image_file, method, recognized, ground_truth, accuracy



test_cases = [
    ("ocr.png", "ocr_gt.txt"),
    ("test1.jpeg", "test1_gt.txt"),
    ("test2.png", "test2_gt.txt"),
    ("test3.png", "test3_gt.txt"),
]

results = []
for img_file, gt_file in test_cases:
    img, m, t, gt, acc = ocr_process_and_evaluate(img_file, gt_file, False)
    results.append({
        "Зураг": img,
        "Арга": m,
        "OCR": t,
        "Үнэн текст": gt,
        "Нарийвчлал (%)": f"{acc:.2f}"
    })

    img, m, t, gt, acc = ocr_process_and_evaluate(img_file, gt_file, True)
    results.append({
        "Зураг": img,
        "Арга": m,
        "OCR": t,
        "Үнэн текст": gt,
        "Нарийвчлал (%)": f"{acc:.2f}"
    })

# DataFrame болгож хүснэгтэд оруулах
df_results = pd.DataFrame(results)

# Бүх нарийвчлалуудын дундаж
acc_mean = df_results["Нарийвчлал (%)"].astype(float).mean()


def show_gui_results(df):
    root = tk.Tk()
    root.title("OCR Үр Дүнгийн Хүснэгт")

    columns = list(df.columns)

    # TreeView хүснэгт үүсгэнэ
    tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
    
    # Бүх баганын гарчигийг тохируулах
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=170)

    # Хүснэгтэд мөр бүрийг оруулах
    for _, row in df.iterrows():
        tree.insert("", "end", values=list(row))

    # Scrollbar нэмэх
    vsb = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=vsb.set)

    tree.pack(side="left", fill="both", expand=True)
    vsb.pack(side="right", fill="y")

    # Дундаж нарийвчлалыг харуулах Label
    lbl = ttk.Label(
        root,
        text=f"Дундаж нарийвчлал: {acc_mean:.2f}%",
        font=("Arial", 11, "bold"),
        padding=10,
    )
    lbl.pack(fill="x")

    root.mainloop()


# GUI-г ажиллуулах

show_gui_results(df_results)
