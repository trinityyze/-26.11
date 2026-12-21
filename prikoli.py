import os
import sys
import csv
import tempfile
import base64
import platform
import datetime
import subprocess
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
try:
    import psutil
except ImportError:
    psutil = None
if sys.platform == "win32":
    import winreg
ICON_B64 = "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"
def get_cpu_name():
    if sys.platform == "win32":
        try:
            key = winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            )
            name, _ = winreg.QueryValueEx(key, "ProcessorNameString")
            winreg.CloseKey(key)
            if name and name.strip():
                return name.strip()
        except Exception:
            pass
    proc = platform.processor()
    return proc if proc else "Неизвестный процессор"
class DiagnosticApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Диагностическая утилита ПК")
        self.root.geometry("820x580")
        self.root.minsize(740, 520)
        self.root.configure(bg="#f2f4f7")
        self._set_window_icon()
        if psutil is None:
            messagebox.showerror(
                "Ошибка",
                "Не установлена библиотека psutil.\nВыполните в терминале: pip install psutil",
            )
            self.root.destroy()
            return
        self.cpu_points = [0.0] * 30
        self.ram_points = [0.0] * 30
        self.history = []
        self.running = True
        self._temp_cache = None
        self._temp_ts = 0.0
        self._temp_backend = None
        self._init_styles()
        self._create_widgets()
        self._fill_system_info()
        self._tick()
    def _set_window_icon(self):
        try:
            ico_bytes = base64.b64decode(ICON_B64)
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".ico")
            tmp.write(ico_bytes)
            tmp.close()
            self._ico_path = tmp.name
            self.root.iconbitmap(self._ico_path)
        except Exception:
            pass
    def _init_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f2f4f7")
        style.configure("Card.TLabelframe", background="#ffffff", foreground="#1f2937", font=("Segoe UI", 10, "bold"))
        style.configure("Card.TLabelframe.Label", background="#ffffff", foreground="#111827", font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", background="#ffffff", foreground="#374151", font=("Segoe UI", 9))
        style.configure("Top.TLabel", background="#000000", foreground="#ffffff", font=("Segoe UI", 11, "bold"))
        style.configure("Btn.TButton", font=("Segoe UI", 9), padding=5)
        style.configure("Green.Horizontal.TProgressbar", troughcolor="#e5e7eb", background="#16a34a")
        style.configure("Red.Horizontal.TProgressbar", troughcolor="#e5e7eb", background="#dc2626")
    def _create_widgets(self):
        top = tk.Frame(self.root, bg="#000000", height=44)
        top.pack(fill="x")
        top.pack_propagate(False)
        ttk.Label(top, text="Диагностическая утилита ПК", style="Top.TLabel").pack(side="left", padx=14)
        self.status_lbl = tk.Label(
            top,
            text="Мониторинг активен",
            bg="#15803d",
            fg="#ffffff",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=2,
        )
        self.status_lbl.pack(side="right", padx=14)
        body = ttk.Frame(self.root)
        body.pack(fill="both", expand=True, padx=12, pady=10)
        info_box = ttk.LabelFrame(body, text="Сведения о системе", style="Card.TLabelframe", padding=10)
        info_box.pack(fill="x", pady=(0, 8))
        self.os_lbl = ttk.Label(info_box, text="ОС: ...")
        self.os_lbl.grid(row=0, column=0, sticky="w", pady=2)
        self.cpu_lbl = ttk.Label(info_box, text="Процессор: ...")
        self.cpu_lbl.grid(row=1, column=0, sticky="w", pady=2)
        self.ram_lbl = ttk.Label(info_box, text="Оперативная память: ...")
        self.ram_lbl.grid(row=2, column=0, sticky="w", pady=2)
        mid = ttk.Frame(body)
        mid.pack(fill="x", pady=(0, 8))
        cpu_box = ttk.LabelFrame(mid, text="Процессор (CPU)", style="Card.TLabelframe", padding=10)
        cpu_box.pack(side="left", fill="both", expand=True, padx=(0, 5))
        self.cpu_val = ttk.Label(cpu_box, text="Загрузка: 0.0%", font=("Segoe UI", 10, "bold"))
        self.cpu_val.pack(anchor="w")
        self.cpu_bar = ttk.Progressbar(cpu_box, length=240, mode="determinate", style="Green.Horizontal.TProgressbar")
        self.cpu_bar.pack(fill="x", pady=6)
        self.cores_lbl = ttk.Label(cpu_box, text="По ядрам: -", wraplength=340)
        self.cores_lbl.pack(anchor="w")
        self.temp_lbl = ttk.Label(cpu_box, text="Температура: н/д")
        self.temp_lbl.pack(anchor="w", pady=(2, 0))
        ram_box = ttk.LabelFrame(mid, text="Память (RAM)", style="Card.TLabelframe", padding=10)
        ram_box.pack(side="left", fill="both", expand=True, padx=(5, 0))
        self.ram_val = ttk.Label(ram_box, text="Использовано: 0.0%", font=("Segoe UI", 10, "bold"))
        self.ram_val.pack(anchor="w")
        self.ram_bar = ttk.Progressbar(ram_box, length=240, mode="determinate", style="Green.Horizontal.TProgressbar")
        self.ram_bar.pack(fill="x", pady=6)
        self.ram_detail = ttk.Label(ram_box, text="Занято: - / Доступно: -")
        self.ram_detail.pack(anchor="w")
        chart_box = ttk.LabelFrame(body, text="График нагрузки (CPU - синий, RAM - оранжевый)", style="Card.TLabelframe", padding=8)
        chart_box.pack(fill="x", pady=(0, 8))
        self.canvas = tk.Canvas(chart_box, height=110, bg="#f9fafb", highlightthickness=1, highlightbackground="#d1d5db")
        self.canvas.pack(fill="x")
        disk_box = ttk.LabelFrame(body, text="Логические диски", style="Card.TLabelframe", padding=8)
        disk_box.pack(fill="both", expand=True, pady=(0, 8))
        cols = ("device", "fstype", "total", "used", "free", "percent")
        self.tree = ttk.Treeview(disk_box, columns=cols, show="headings", height=3)
        self.tree.heading("device", text="Диск")
        self.tree.heading("fstype", text="ФС")
        self.tree.heading("total", text="Всего (ГБ)")
        self.tree.heading("used", text="Занято (ГБ)")
        self.tree.heading("free", text="Свободно (ГБ)")
        self.tree.heading("percent", text="Заполнение (%)")
        for col, w in zip(cols, (85, 80, 100, 100, 110, 110)):
            self.tree.column(col, width=w, anchor="center")
        self.tree.pack(fill="both", expand=True)
        bottom = ttk.Frame(body)
        bottom.pack(fill="x")
        self.toggle_btn = ttk.Button(bottom, text="Пауза", style="Btn.TButton", command=self._toggle)
        self.toggle_btn.pack(side="left", padx=(0, 6))
        ttk.Button(bottom, text="Обновить сейчас", style="Btn.TButton", command=self._refresh_once).pack(side="left", padx=(0, 6))
        ttk.Button(bottom, text="Сохранить отчет", style="Btn.TButton", command=self._save_report).pack(side="right")
    def _fill_system_info(self):
        pc_name = platform.node()
        os_ver = f"{platform.system()} {platform.release()} ({platform.machine()})"
        self.os_lbl.config(text=f"Компьютер: {pc_name}    ОС: {os_ver}")
        cpu_name = get_cpu_name()
        phys = psutil.cpu_count(logical=False) or 1
        logi = psutil.cpu_count(logical=True) or 1
        freq = psutil.cpu_freq()
        freq_str = f"{freq.max:.0f} МГц" if freq and freq.max else "н/д"
        self.cpu_lbl.config(text=f"Процессор: {cpu_name}    Ядра: {phys}/{logi}    Частота: {freq_str}")
        mem = psutil.virtual_memory()
        total_gb = mem.total / (1024 ** 3)
        self.ram_lbl.config(text=f"Установлено ОЗУ: {total_gb:.2f} ГБ")
    def _update_disks(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for p in psutil.disk_partitions(all=False):
            try:
                u = psutil.disk_usage(p.mountpoint)
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        p.device,
                        p.fstype or "-",
                        f"{u.total / (1024 ** 3):.2f}",
                        f"{u.used / (1024 ** 3):.2f}",
                        f"{u.free / (1024 ** 3):.2f}",
                        f"{u.percent}%",
                    ),
                )
            except PermissionError:
                continue
    def _draw_chart(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w < 20 or h < 20:
            return
        for p in (25, 50, 75):
            y = h - (p / 100.0) * (h - 10) - 5
            self.canvas.create_line(0, y, w, y, fill="#e5e7eb", dash=(3, 3))
        step = w / (len(self.cpu_points) - 1)
        cpu_coords = []
        ram_coords = []
        for i, (c, r) in enumerate(zip(self.cpu_points, self.ram_points)):
            x = i * step
            yc = h - (c / 100.0) * (h - 12) - 6
            yr = h - (r / 100.0) * (h - 12) - 6
            cpu_coords.extend((x, yc))
            ram_coords.extend((x, yr))
        if len(cpu_coords) >= 4:
            self.canvas.create_line(cpu_coords, fill="#2563eb", width=2)
            self.canvas.create_line(ram_coords, fill="#ea580c", width=2)
    def _wmi_temp_c(self):
        if sys.platform != "win32":
            return None
        try:
            ps = (
                "Get-CimInstance -Namespace root/WMI "
                "-ClassName MSAcpi_ThermalZoneTemperature "
                "-ErrorAction SilentlyContinue | "
                "Select-Object -ExpandProperty CurrentTemperature"
            )
            out = subprocess.check_output(
                ["powershell", "-NoProfile", "-Command", ps],
                stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                timeout=3,
            )
            for line in out.decode(errors="ignore").splitlines():
                line = line.strip()
                if not line.isdigit():
                    continue
                c = int(line) / 10.0 - 273.15
                if 10 <= c <= 110:
                    return c
        except Exception:
            pass
        return None
    def _psutil_temp_c(self):
        if not hasattr(psutil, "sensors_temperatures"):
            return None
        try:
            temps = psutil.sensors_temperatures()
            if not temps:
                return None
            for name, entries in temps.items():
                if entries:
                    c = float(entries[0].current)
                    if 10 <= c <= 110:
                        return c
        except Exception:
            pass
        return None
    def _get_cpu_temp(self):
        now = time.monotonic()
        if now - self._temp_ts < 2.0:
            return self._temp_cache
        val = None
        if self._temp_backend in (None, "wmi"):
            val = self._wmi_temp_c()
            if val is not None:
                self._temp_backend = "wmi"
        if val is None and self._temp_backend in (None, "psutil"):
            val = self._psutil_temp_c()
            if val is not None:
                self._temp_backend = "psutil"
        self._temp_cache = val
        self._temp_ts = now
        return val
    def _refresh_once(self):
        cpu_total = psutil.cpu_percent(interval=None)
        per_core = psutil.cpu_percent(interval=None, percpu=True)
        mem = psutil.virtual_memory()
        self.cpu_val.config(text=f"Загрузка: {cpu_total:.1f}%")
        self.cpu_bar["value"] = cpu_total
        self.cpu_bar.config(
            style="Red.Horizontal.TProgressbar" if cpu_total >= 85 else "Green.Horizontal.TProgressbar"
        )
        cores_str = "  ".join(f"Ядро {i + 1}: {v:.0f}%" for i, v in enumerate(per_core[:8]))
        self.cores_lbl.config(text=f"По ядрам: {cores_str}")
        temp = self._get_cpu_temp()
        self.temp_lbl.config(
            text=f"Температура процессора: {temp:.0f}°C" if temp is not None
            else "Температура процессора: н/д"
        )
        used_gb = mem.used / (1024 ** 3)
        avail_gb = mem.available / (1024 ** 3)
        self.ram_val.config(text=f"Использовано: {mem.percent:.1f}%")
        self.ram_bar["value"] = mem.percent
        self.ram_bar.config(
            style="Red.Horizontal.TProgressbar" if mem.percent >= 85 else "Green.Horizontal.TProgressbar"
        )
        self.ram_detail.config(text=f"Занято: {used_gb:.2f} ГБ из {avail_gb + used_gb:.2f} ГБ")
        self.cpu_points.append(cpu_total)
        self.cpu_points.pop(0)
        self.ram_points.append(mem.percent)
        self.ram_points.pop(0)
        self._draw_chart()
        self._update_disks()
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append((ts, cpu_total, mem.percent))
        if len(self.history) > 100:
            self.history.pop(0)
    def _tick(self):
        if self.running:
            self._refresh_once()
        self.root.after(1000, self._tick)
    def _toggle(self):
        self.running = not self.running
        if self.running:
            self.toggle_btn.config(text="Пауза")
            self.status_lbl.config(text="Мониторинг активен", bg="#15803d")
        else:
            self.toggle_btn.config(text="Продолжить")
            self.status_lbl.config(text="Пауза", bg="#b45309")
    def _save_report(self):
        now_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M")
        filepath = filedialog.asksaveasfilename(
            title="Сохранить отчет",
            defaultextension=".txt",
            initialfile=f"otchet_pk_{now_str}.txt",
            filetypes=[
                ("Текстовый файл (TXT)", "*.txt"),
                ("Таблица для Excel (CSV)", "*.csv"),
                ("Документ Word - Times New Roman (RTF)", "*.rtf"),
            ],
        )
        if not filepath:
            return
        dt_text = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        pc_name = platform.node()
        os_name = f"{platform.system()} {platform.release()}"
        cpu_name = get_cpu_name()
        mem = psutil.virtual_memory()
        cpu_now = self.cpu_points[-1]
        temp = self._get_cpu_temp()
        lines = [
            "Отчет по диагностике ПК",
            f"Дата проверки: {dt_text}",
            f"Имя компьютера: {pc_name}",
            f"Операционная система: {os_name}",
            f"Процессор: {cpu_name}",
            f"Температура процессора: {temp:.0f}°C" if temp is not None else "Температура процессора: н/д",
            f"Загрузка процессора: {cpu_now:.1f}%",
            f"Оперативная память: {mem.used / (1024 ** 3):.2f} ГБ из {mem.total / (1024 ** 3):.2f} ГБ ({mem.percent}%)",
            "",
            "Диски:",
        ]
        for row_id in self.tree.get_children():
            v = self.tree.item(row_id)["values"]
            lines.append(f"Диск {v[0]} ({v[1]}): свободно {v[4]} ГБ из {v[2]} ГБ ({v[5]})")
        lines.append("")
        lines.append("Последние замеры:")
        for ts, c, r in self.history[-15:]:
            lines.append(f"{ts} - CPU: {c:.1f}%, RAM: {r:.1f}%")
        try:
            ext = os.path.splitext(filepath)[1].lower()
            if ext == ".csv":
                with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
                    writer = csv.writer(f, delimiter=";")
                    writer.writerow(["Дата и время", "Компьютер", "Процессор", "CPU (%)", "RAM (%)"])
                    for ts, c, r in self.history:
                        writer.writerow([ts, pc_name, cpu_name, f"{c:.1f}", f"{r:.1f}"])
            elif ext == ".rtf":
                rtf_body = []
                for line in lines:
                    esc = []
                    for ch in line:
                        code_pt = ord(ch)
                        if ch in ("\\", "{", "}"):
                            esc.append("\\" + ch)
                        elif code_pt > 127:
                            esc.append(f"\\u{code_pt}?")
                        else:
                            esc.append(ch)
                    rtf_body.append("".join(esc) + "\\par")
                rtf_doc = (
                    "{\\rtf1\\ansi\\deff0{\\fonttbl{\\f0\\froman\\fcharset204 Times New Roman;}}"
                    "\\f0\\fs24 " + "\n".join(rtf_body) + "}"
                )
                with open(filepath, "w", encoding="ascii") as f:
                    f.write(rtf_doc)
            else:
                with open(filepath, "w", encoding="utf-8-sig") as f:
                    f.write("\n".join(lines))
            messagebox.showinfo("Готово", f"Отчет сохранен:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{e}")
if __name__ == "__main__":
    root = tk.Tk()
    app = DiagnosticApp(root)
    root.mainloop()
