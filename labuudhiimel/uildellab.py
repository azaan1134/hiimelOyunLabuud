import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QSpinBox, QPushButton, QTextEdit, QComboBox, QGroupBox
)
from PyQt5.QtCore import Qt, QTimer
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure



class MemorySimulator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Санах ойн симуляцийн лаборатори (6 даалгавар)")
        self.setGeometry(150, 80, 1500, 800)

        main_layout = QHBoxLayout()

        # === Зүүн тал (удирдлага) ===
        control_group = QGroupBox("⚙️ Тохиргоо хэсэг")
        control_layout = QVBoxLayout()

        self.task_label = QLabel("Даалгавар сонго:")
        self.task_combo = QComboBox()
        self.task_combo.addItems([
            "1. Base/Limit allocation",
            "2. N процесс байршуулалт (Animation)",
            "3. Солилцоо (Swapping) тайлбар",
            "4. Үр ашигтай хандалтын хугацаа (200ns,10ns,70%)",
            "5. Үр ашигтай хандалтын хугацаа (300ns,30ns,60%)",
            "6. Swapping Simulation (Animation)"
        ])

        self.proc_label = QLabel("📊 Процессын тоо:")
        self.proc_spin = QSpinBox()
        self.proc_spin.setRange(1, 10)
        self.proc_spin.setValue(3)

        self.start_btn = QPushButton("▶ Симуляци ажиллуулах")
        self.start_btn.setStyleSheet("background-color:#0078D7;color:white;font-weight:bold;padding:6px;")
        self.start_btn.clicked.connect(self.update_graph)

        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setStyleSheet("background-color:#f9f9f9;border:1px solid #ddd;font-size:13px;")

        for w in [self.task_label, self.task_combo, self.proc_label, self.proc_spin, self.start_btn]:
            control_layout.addWidget(w)
        control_layout.addWidget(QLabel("📋 Үр дүн:"))
        control_layout.addWidget(self.text_area)
        control_group.setLayout(control_layout)

        # === Баруун тал (график) ===
        graph_group = QGroupBox("📈 График дүрслэл")
        graph_layout = QVBoxLayout()
        self.figure = Figure(figsize=(9, 5))
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        graph_layout.addWidget(self.canvas)
        graph_group.setLayout(graph_layout)

        main_layout.addWidget(control_group, 3)
        main_layout.addWidget(graph_group, 6)
        self.setLayout(main_layout)

        # Timer for animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.animate_swapping)
        self.animation_index = 0
        self.swapping_data = []
        self.memory_size = 7

    # === Үндсэн функц ===
    def update_graph(self):
        task = self.task_combo.currentIndex()
        self.ax.clear()
        self.text_area.clear()
        self.timer.stop()

        if task == 0:
            self.task1()
        elif task == 1:
            self.task2_animation()
        elif task == 2:
            self.task3_description()
        elif task == 3:
            self.task4_eat()
        elif task == 4:
            self.task5_eat()
        elif task == 5:
            self.task6_swapping_animation()

    # === 1-р даалгавар ===
    def task1(self):
        colors = ["#FF6B6B", "#4D96FF"]
        data = [("P1", 0, 3), ("P2", 3, 4)]
        self.ax.set_xlim(0, 7)
        for i, (name, base, limit) in enumerate(data):
            self.ax.barh(0, limit, left=base, color=colors[i], edgecolor='black')
            self.ax.text(base + limit/2, 0, name, ha='center', va='center', color='white', fontsize=12)
        self.ax.set_title("1️⃣ Base/Limit Allocation", fontsize=14)
        self.text_area.setText("Base/Limit allocation:\n\nP1 = Base 0, Limit 3\nP2 = Base 3, Limit 4")
        self.canvas.draw()

        # === 2-р даалгавар ===
    def task2_animation(self):
        self.ax.clear()
        self.text_area.setText(
            "Даалгавар 2: 3 процесс дарааллаар ажиллаж байна.\n"
            "A=4K (3 удаа), B=2K (4 удаа), C=3K (2 удаа)\n"
            "Санах ойн хэмжээ = 7K\n"
            "➡ Процессууд RAM-д ээлжлэн ачаалагдаж байна."
        )

        self.processes = [
            {"name": "A", "size": 4, "repeat": 3, "color": "#FF6B6B"},
            {"name": "B", "size": 2, "repeat": 4, "color": "#4D96FF"},
            {"name": "C", "size": 3, "repeat": 2, "color": "#6BCB77"}
        ]
        self.memory_blocks = []
        self.animation_index = 0
        self.swapping_data = self.generate_swapping_steps_2()
        self.timer.timeout.disconnect()  # хуучин animation-оос салгах
        self.timer.timeout.connect(self.animate_task2)
        self.timer.start(1200)

    def generate_swapping_steps_2(self):
        """2-р даалгаврын үе шат (IN/OUT үйлдлүүдийг үүсгэнэ)"""
        steps = []
        mem_used = 0
        memory = []

        for p in self.processes:
            for _ in range(p["repeat"]):
                # Хэрэв RAM багтахгүй бол clear хийж OUT болгоно
                if mem_used + p["size"] > self.memory_size:
                    out_list = list(memory)
                    for out in out_list:
                        memory.remove(out)
                        mem_used -= out["size"]
                        steps.append(("OUT", out["name"], mem_used, list(memory)))

                # IN хийнэ
                memory.append(p)
                mem_used += p["size"]
                steps.append(("IN", p["name"], mem_used, list(memory)))

        return steps

    def animate_task2(self):
        """2-р даалгаврын хөдөлгөөнт дүрслэл"""
        if self.animation_index >= len(self.swapping_data):
            self.timer.stop()
            self.text_area.append("\n✅ Simulation дууслаа.")
            return

        action, name, mem_used, mem_state = self.swapping_data[self.animation_index]
        self.ax.clear()

        y = 0
        for p in mem_state:
            self.ax.barh(0, p["size"], left=y, color=p["color"], edgecolor="black")
            self.ax.text(y + p["size"]/2, 0, p["name"], ha="center", va="center", color="white", fontsize=12)
            y += p["size"]

        self.ax.set_xlim(0, self.memory_size)
        self.ax.set_ylim(-1, 1)
        self.ax.set_title("2️ N процессын ачаалалт (Animation)", fontsize=15)
        self.ax.set_xlabel("Memory (K)")

        if action == "IN":
            self.text_area.append(f"➡ {name} орлоо ({mem_used}/{self.memory_size}K)")
        else:
            self.text_area.append(f"⬅ {name} гарлаа ({mem_used}/{self.memory_size}K)")

        self.canvas.draw()
        self.animation_index += 1

    # === 3-р даалгавар ===
    def task3_description(self):
        text = (
            "Swapping гэдэг нь санах ой дүүрэх үед процессуудыг түр хадгалах сан (disk)-д "
            "хуулж, дараа нь буцаан санах ойд оруулж ажиллуулах арга юм.\n\n"
            "➡ Үүний зорилго нь олон процессийг бага хэмжээний RAM-д ээлжлэн ажиллуулах юм."
        )
        self.ax.text(0.5, 0.5, "SWAPPING CONCEPT", ha='center', va='center', fontsize=18)
        self.text_area.setText(text)
        self.canvas.draw()

    # === 4-р даалгавар ===
    def task4_eat(self):
        mem_time, cache_time, hit_rate = 200, 10, 0.7
        eat = hit_rate * cache_time + (1 - hit_rate) * mem_time
        self.ax.bar(["Memory", "Cache", "Effective"], [mem_time, cache_time, eat], color=["#FF6B6B", "#4D96FF", "#6BCB77"])
        self.ax.set_title("4️ Effective Access Time (EAT)", fontsize=14)
        self.text_area.setText(
            f"Санах ойд хандах хугацаа: {mem_time}ns\n"
            f"Кэшид хандах хугацаа: {cache_time}ns\n"
            f"Hit Rate: {hit_rate*100}%\n\n"
            f"✅ Effective Access Time = {eat:.2f} ns"
        )
        self.canvas.draw()

    # === 5-р даалгавар ===
    def task5_eat(self):
        mem_time, cache_time, hit_rate = 300, 30, 0.6
        eat = hit_rate * cache_time + (1 - hit_rate) * mem_time
        self.ax.bar(["Memory", "Cache", "Effective"], [mem_time, cache_time, eat], color=["#FF6B6B", "#4D96FF", "#6BCB77"])
        self.ax.set_title("5️ Effective Access Time (EAT)", fontsize=14)
        self.text_area.setText(
            f"Санах ойд хандах хугацаа: {mem_time}ns\n"
            f"Кэшид хандах хугацаа: {cache_time}ns\n"
            f"Hit Rate: {hit_rate*100}%\n\n"
            f"✅ Effective Access Time = {eat:.2f} ns"
        )
        self.canvas.draw()

    # === 6-р даалгавар ===
    def task6_swapping_animation(self):
        self.text_area.setText(
            "Swapping Simulation эхэллээ...\n\n"
            "Санах ойн хэмжээ = 7K\nПроцессууд:\nA=4K, B=2K, C=3K\n"
            "➡ Хэрэв шинэ процесс орж ирэхэд RAM багтахгүй бол хуучныг SWAP OUT хийнэ."
        )
        self.processes = [
            {"name": "A", "size": 4, "color": "#FF6B6B"},
            {"name": "B", "size": 2, "color": "#4D96FF"},
            {"name": "C", "size": 3, "color": "#6BCB77"}
        ]
        self.memory_blocks = []
        self.animation_index = 0
        self.swapping_data = self.generate_swapping_steps_6()
        self.timer.start(1000)

    def generate_swapping_steps_6(self):
        steps = []
        mem_used = 0
        memory = []
        for p in self.processes * 2:
            if mem_used + p["size"] > self.memory_size:
                out = memory.pop(0)
                mem_used -= out["size"]
                steps.append(("OUT", out["name"], mem_used, list(memory)))
            memory.append(p)
            mem_used += p["size"]
            steps.append(("IN", p["name"], mem_used, list(memory)))
        return steps

    # === Animation step ===
    def animate_swapping(self):
        if self.animation_index >= len(self.swapping_data):
            self.timer.stop()
            self.text_area.append("\n✅ Simulation дууслаа.")
            return

        action, name, mem_used, mem_state = self.swapping_data[self.animation_index]
        self.ax.clear()
        y = 0
        for p in mem_state:
            self.ax.barh(0, p["size"], left=y, color=p["color"], edgecolor="black")
            self.ax.text(y + p["size"]/2, 0, p["name"], ha="center", va="center", color="white", fontsize=12)
            y += p["size"]

        self.ax.set_xlim(0, self.memory_size)
        self.ax.set_ylim(-1, 1)
        self.ax.set_title("Swapping Animation", fontsize=16)
        self.ax.set_xlabel("Memory (K)")
        if action == "IN":
            self.text_area.append(f"➡ {name} орлоо ({mem_used}/{self.memory_size}K)")
        else:
            self.text_area.append(f"⬅ {name} гарлаа ({mem_used}/{self.memory_size}K)")
        self.canvas.draw()
        self.animation_index += 1


if _name_ == "_main_":
    app = QApplication(sys.argv)
    window = MemorySimulator()
    window.show()
    sys.exit(app.exec_())
