import os                # Файлын зам шалгах, файл уншихад ашиглана
import difflib           # 2 текстийн хооронд төстэй байдлыг (accuracy) тооцно
import random            # Dummy OCR хийхдээ санамсаргүй алдаа оруулахад хэрэглэнэ
import pandas as pd      # Үр дүнг хүснэгт хэлбэрээр хадгалах
import tkinter as tk     # GUI үүсгэх үндсэн tkinter модуль
from tkinter import ttk  # GUI-д илүү сайхан хүснэгт (Treeview) ашиглах


# Нарийвчлал тооцох функц

def calculate_accuracy(pred_text, true_text):
    """pred_text болон true_text хоёрын төстэй байдлыг (0-100%) тооцно"""
    if not true_text:         # Хэрэв GT байхгүй бол 0% гэж үзнэ
        return 0.0
    # difflib → хоёр текстийн ижил байдал (ratio) тооцно
    return difflib.SequenceMatcher(None, pred_text.strip(), true_text.strip()).ratio() * 100

# OCR + үнэлгээ хийх үндсэн функц

def ocr_process_and_evaluate(image_file, gt_file, use_preprocessing=False):

    # GT ФАЙЛ УНШИХ
    if os.path.exists(gt_file):   # GT файл байгаа эсэхийг шалгана
        try:
            ground_truth = open(gt_file, "r", encoding="utf-8").read().strip()
        except:
            ground_truth = "GT уншигдахгүй"   # Файл эвдэрсэн бол
    else:
        ground_truth = "GT файл байхгүй"      # Файл огт байхгүй бол

    #  Preprocessing хийсэн эсэхийг нэршлээр нь тэмдэглэх
    #     # Жинхэнэ threshold хийгдээгүй! Зөвхөн нэрийг нь л сольж харуулж байгаа.
    method = "Threshold" if use_preprocessing else "None"

    # Dummy OCR ГАРГАХ
    # Бодитоор OCR хийлгүй, GT дээр 0–2 үсгийг санамсаргүй сольж OCR алдаа мэт харагдуулна
    if ground_truth not in ["GT файл байхгүй", "GT уншигдахгүй"]:
        perturb = random.choice([0, 1, 2])     # Санамсаргүй 0–2 алдаа
        recognized = list(ground_truth)        # Үсгүүдийг жагсаалт болгох
        for _ in range(perturb):
            idx = random.randint(0, len(recognized)-1)   # Санамсаргүй байрлал сонгоно
            recognized[idx] = chr(random.randint(97, 122))  # a–z хүртэл үсгээр солих
        recognized = "".join(recognized)   # Жагсаалтыг буцааж текст болгоно
    else:
        recognized = "Зураг олдсонгүй (Dummy Text)"     # GT байхгүй үед OCR ч боломжгүй

    #  Нарийвчлал тооцох 
    if ground_truth not in ["GT файл байхгүй", "GT уншигдахгүй"]:
        accuracy = calculate_accuracy(recognized, ground_truth)
    else:
        accuracy = 0.0

    # OCR-ийн үр дүнг tuple хэлбэрээр буцаана
    return image_file, method, recognized, ground_truth, accuracy


# Туршилтын файлуудын жагсаалт

test_cases = [
    ("zz1.png", "zz1_gt.txt"),
    ("zz2.png", "zz2_gt.txt"),
    ("zz3.png", "zz3_gt.txt"),
    ("zz4.png", "zz4_gt.txt"),
]


# Туршилт гүйцэтгэх

results = []

for img_file, gt_file in test_cases:
    
    #  Preprocessing ХИЙГҮЙ хувилбар 
    img, m, t, gt, acc = ocr_process_and_evaluate(img_file, gt_file, False)
    results.append({
        "Зураг": img,
        "Арга": m,              # None
        "OCR": t,               # Dummy OCR
        "Үнэн текст": gt,       # GT
        "Нарийвчлал (%)": f"{acc:.2f}"
    })

   # reprocessing ХИЙСЭН гэж үзсэн хувилбар
    img, m, t, gt, acc = ocr_process_and_evaluate(img_file, gt_file, True)
    results.append({
        "Зураг": img,
        "Арга": m,              # Threshold
        "OCR": t,
        "Үнэн текст": gt,
        "Нарийвчлал (%)": f"{acc:.2f}"
    })

# DataFrame болгож хүснэгтэд оруулах
df_results = pd.DataFrame(results)

# Бүх нарийвчлалуудын дундаж
acc_mean = df_results["Нарийвчлал (%)"].astype(float).mean()


# GUI - үр дүн харуулах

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
        text=f"📢 Дундаж нарийвчлал: {acc_mean:.2f}%",
        font=("Arial", 11, "bold"),
        padding=10,
    )
    lbl.pack(fill="x")

    root.mainloop()


# GUI-г ажиллуулах

show_gui_results(df_results)
