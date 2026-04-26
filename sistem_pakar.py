# tugas responsi kb
# sistem pakar buat cek kerusakan motor

import tkinter as tk
from tkinter import messagebox

# data knowledge base nya

daftar_kerusakan = {
    "busi_rusak": {
        "nama": "Busi Rusak / Kotor",
        "gejala": ["mesin_susah_nyala", "tarikan_berat", "boros_bensin", "suara_brebet"],
        "solusi": [
            "Bersihkan atau ganti busi baru",
            "Periksa gap busi (0.6-0.8mm)",
            "Ganti setiap 6000-8000 km"
        ],
        "tingkat": "Ringan"
    },
    "karburator_kotor": {
        "nama": "Karburator Kotor",
        "gejala": ["mesin_susah_nyala", "tarikan_berat", "boros_bensin", "rpm_tidak_stabil", "mesin_mati_mendadak"],
        "solusi": [
            "Bersihkan karburator dengan carb cleaner",
            "Periksa jarum pelampung",
            "Setel angin karburator"
        ],
        "tingkat": "Sedang"
    },
    "aki_soak": {
        "nama": "Aki Soak / Lemah",
        "gejala": ["mesin_susah_nyala", "lampu_redup", "klakson_lemah", "starter_lemah"],
        "solusi": [
            "Cas aki atau ganti baru",
            "Periksa terminal aki (karat/kendor)",
            "Cek kiprok/regulator"
        ],
        "tingkat": "Ringan"
    },
    "rantai_kendor": {
        "nama": "Rantai Kendor / Aus",
        "gejala": ["suara_berisik", "tarikan_berat", "rantai_bunyi", "akselerasi_lambat"],
        "solusi": [
            "Setel ketegangan rantai",
            "Lumasi rantai secara rutin",
            "Ganti rantai jika sudah aus"
        ],
        "tingkat": "Ringan"
    },
    "kampas_rem_tipis": {
        "nama": "Kampas Rem Tipis",
        "gejala": ["rem_kurang_pakem", "suara_berdecit", "handle_rem_dalam", "jarak_rem_jauh"],
        "solusi": [
            "Ganti kampas rem baru",
            "Periksa minyak rem",
            "Cek piringan rem (disc brake)"
        ],
        "tingkat": "Sedang"
    },
    "cvt_bermasalah": {
        "nama": "CVT Bermasalah (Matic)",
        "gejala": ["tarikan_berat", "suara_berisik", "akselerasi_lambat", "bau_terbakar", "rpm_tinggi_lambat"],
        "solusi": [
            "Ganti roller CVT",
            "Periksa v-belt (sobek/aus)",
            "Bersihkan rumah CVT"
        ],
        "tingkat": "Berat"
    },
    "radiator_bocor": {
        "nama": "Radiator Bocor / Overheat",
        "gejala": ["mesin_overheat", "air_radiator_berkurang", "asap_putih", "performa_turun"],
        "solusi": [
            "Tambah air radiator / coolant",
            "Cek kebocoran selang radiator",
            "Ganti thermostat jika perlu"
        ],
        "tingkat": "Berat"
    },
    "injeksi_error": {
        "nama": "Sistem Injeksi Error",
        "gejala": ["lampu_indikator_nyala", "mesin_susah_nyala", "boros_bensin", "rpm_tidak_stabil", "mesin_mati_mendadak"],
        "solusi": [
            "Scan ECU di bengkel resmi",
            "Bersihkan throttle body",
            "Periksa sensor TPS dan O2"
        ],
        "tingkat": "Berat"
    }
}

daftar_gejala = {
    "mesin_susah_nyala": "Mesin susah dinyalakan",
    "tarikan_berat": "Tarikan terasa berat",
    "boros_bensin": "Boros bahan bakar",
    "suara_brebet": "Mesin brebet / tersendat",
    "rpm_tidak_stabil": "RPM naik turun tidak stabil",
    "mesin_mati_mendadak": "Mesin mati mendadak",
    "lampu_redup": "Lampu depan redup",
    "klakson_lemah": "Klakson lemah / tidak bunyi",
    "starter_lemah": "Starter elektrik lemah",
    "suara_berisik": "Ada suara berisik dari mesin/rantai",
    "rantai_bunyi": "Rantai berbunyi kletek-kletek",
    "akselerasi_lambat": "Akselerasi lambat",
    "rem_kurang_pakem": "Rem kurang pakem",
    "suara_berdecit": "Rem berbunyi decit",
    "handle_rem_dalam": "Handle rem terlalu dalam",
    "jarak_rem_jauh": "Jarak pengereman jauh",
    "bau_terbakar": "Ada bau terbakar",
    "rpm_tinggi_lambat": "RPM tinggi tapi laju lambat",
    "mesin_overheat": "Mesin cepat panas / overheat",
    "air_radiator_berkurang": "Air radiator sering berkurang",
    "asap_putih": "Keluar asap putih dari knalpot",
    "performa_turun": "Performa mesin menurun drastis",
    "lampu_indikator_nyala": "Lampu indikator MIL menyala",
}


# proses forward chaining
def diagnosis(gejala_dipilih):
    hasil = []

    for kode, data in daftar_kerusakan.items():
        cocok = [g for g in gejala_dipilih if g in data["gejala"]]
        jumlah_cocok = len(cocok)
        total_gejala = len(data["gejala"])

        if jumlah_cocok >= 2:
            confidence = round((jumlah_cocok / total_gejala) * 100, 1)
            nama_cocok = [daftar_gejala[g] for g in cocok]

            hasil.append({
                "nama": data["nama"],
                "confidence": confidence,
                "gejala_cocok": nama_cocok,
                "jumlah_cocok": jumlah_cocok,
                "total_gejala": total_gejala,
                "solusi": data["solusi"],
                "tingkat": data["tingkat"],
            })

    # sort dari yg plg cocok
    hasil.sort(key=lambda x: x["confidence"], reverse=True)
    return hasil


# codingan gui

class AplikasiMotor:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar - Diagnosis Kerusakan Motor")
        self.root.geometry("820x640")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        self.gejala_terpilih = set()
        self.checkbox_vars = {}

        # teks atas
        tk.Label(root, text="Sistem Pakar - Diagnosis Kerusakan Motor",
                 font=("Arial", 16, "bold"), bg="#f0f0f0",
                 fg="#333").pack(pady=(15, 2))
        tk.Label(root, text="Metode Forward Chaining | 8 Kerusakan | 23 Gejala",
                 font=("Arial", 9), bg="#f0f0f0",
                 fg="#777").pack(pady=(0, 10))

        # bungkus utama
        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True, padx=15, pady=5)

        # yg kiri buat input
        frame_gejala = tk.LabelFrame(main_frame, text=" Pilih Gejala Motor Anda ",
                                      font=("Arial", 10, "bold"),
                                      bg="#f0f0f0", fg="#444",
                                      padx=10, pady=5)
        frame_gejala.pack(side="left", fill="both", expand=False, padx=(0, 5))

        # bikin bisa di scroll
        canvas = tk.Canvas(frame_gejala, bg="#f0f0f0", width=280,
                           highlightthickness=0)
        scrollbar = tk.Scrollbar(frame_gejala, orient="vertical",
                                 command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#f0f0f0")

        scroll_frame.bind("<Configure>",
                          lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # setting mouse wheel
        def on_scroll(event):
            if event.num == 4:
                canvas.yview_scroll(-1, "units")
            elif event.num == 5:
                canvas.yview_scroll(1, "units")
        canvas.bind_all("<Button-4>", on_scroll)
        canvas.bind_all("<Button-5>", on_scroll)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # nampilin list gejala
        for kode, nama in daftar_gejala.items():
            var = tk.BooleanVar()
            cb = tk.Checkbutton(scroll_frame, text=nama, variable=var,
                                bg="#f0f0f0", fg="#444",
                                font=("Arial", 9), anchor="w",
                                activebackground="#f0f0f0",
                                selectcolor="#fff")
            cb.pack(fill="x", padx=5, pady=1)
            self.checkbox_vars[kode] = var

        # bagian bawah kiri
        bottom = tk.Frame(frame_gejala, bg="#f0f0f0")
        bottom.pack(fill="x", pady=(8, 3))

        self.label_count = tk.Label(bottom, text="Dipilih: 0",
                                    bg="#f0f0f0", fg="#888",
                                    font=("Arial", 9))
        self.label_count.pack()

        btn_frame = tk.Frame(bottom, bg="#f0f0f0")
        btn_frame.pack(fill="x", pady=5)

        tk.Button(btn_frame, text="Diagnosis",
                  command=self.proses, font=("Arial", 10, "bold"),
                  bg="#4a7abc", fg="white", padx=15, pady=6,
                  bd=0, cursor="hand2").pack(side="left", expand=True, fill="x", padx=(0, 3))

        tk.Button(btn_frame, text="Reset",
                  command=self.reset, font=("Arial", 10, "bold"),
                  bg="#aaa", fg="white", padx=15, pady=6,
                  bd=0, cursor="hand2").pack(side="right", expand=True, fill="x", padx=(3, 0))

        # biar nambah otomatis
        for kode, var in self.checkbox_vars.items():
            var.trace_add("write", lambda *args: self.update_count())

        # kotak hasil
        self.frame_hasil = tk.LabelFrame(main_frame, text=" Hasil Diagnosis ",
                                          font=("Arial", 10, "bold"),
                                          bg="#f0f0f0", fg="#444",
                                          padx=10, pady=10)
        self.frame_hasil.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.tampil_kosong()

    def update_count(self):
        count = sum(1 for v in self.checkbox_vars.values() if v.get())
        self.label_count.configure(text=f"Dipilih: {count}")

    def tampil_kosong(self):
        for w in self.frame_hasil.winfo_children():
            w.destroy()
        tk.Label(self.frame_hasil, text="Centang gejala yang dialami\nlalu klik 'Diagnosis'",
                 bg="#f0f0f0", fg="#999", font=("Arial", 10),
                 justify="center").pack(expand=True)

    def reset(self):
        for var in self.checkbox_vars.values():
            var.set(False)
        self.tampil_kosong()

    def proses(self):
        # ngambil list inputan
        dipilih = [k for k, v in self.checkbox_vars.items() if v.get()]

        if len(dipilih) < 2:
            messagebox.showwarning("Peringatan", "Pilih minimal 2 gejala.")
            return

        hasil = diagnosis(dipilih)

        # hapus dulu
        for w in self.frame_hasil.winfo_children():
            w.destroy()

        if not hasil:
            tk.Label(self.frame_hasil, text="Tidak ditemukan kecocokan.\nCoba tambah gejala lain.",
                     bg="#f0f0f0", fg="#999", font=("Arial", 10),
                     justify="center").pack(expand=True)
            return

        # canvas buat hasil
        canvas = tk.Canvas(self.frame_hasil, bg="#f0f0f0",
                           highlightthickness=0)
        sb = tk.Scrollbar(self.frame_hasil, orient="vertical",
                          command=canvas.yview)
        scroll_hasil = tk.Frame(canvas, bg="#f0f0f0")

        scroll_hasil.bind("<Configure>",
                          lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        win = canvas.create_window((0, 0), window=scroll_hasil, anchor="nw")

        def resize(event):
            canvas.itemconfig(win, width=event.width)
        canvas.bind("<Configure>", resize)

        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        tk.Label(scroll_hasil, text=f"Ditemukan {len(hasil)} kemungkinan kerusakan:",
                 bg="#f0f0f0", fg="#555", font=("Arial", 9, "bold"),
                 anchor="w").pack(fill="x", pady=(0, 8))

        for i, r in enumerate(hasil):
            # warna kecocokan
            if r["confidence"] >= 70:
                warna = "#5cb85c"
            elif r["confidence"] >= 40:
                warna = "#f0ad4e"
            else:
                warna = "#d9534f"

            # warna seberapa parah
            if r["tingkat"] == "Berat":
                warna_tingkat = "#d9534f"
            elif r["tingkat"] == "Sedang":
                warna_tingkat = "#f0ad4e"
            else:
                warna_tingkat = "#5cb85c"

            card = tk.Frame(scroll_hasil, bg="white", bd=1, relief="solid",
                            padx=12, pady=8)
            card.pack(fill="x", pady=(0, 6))

            # teks judul penyakit
            header = tk.Frame(card, bg="white")
            header.pack(fill="x")

            tk.Label(header, text=f"{i+1}. {r['nama']}",
                     bg="white", fg="#333", font=("Arial", 10, "bold"),
                     anchor="w").pack(side="left")

            tk.Label(header, text=f"{r['confidence']}%",
                     bg=warna, fg="white", font=("Arial", 9, "bold"),
                     padx=8, pady=1).pack(side="right")

            # bar persentase
            bar_bg = tk.Canvas(card, width=400, height=8, bg="#eee",
                               highlightthickness=0)
            bar_bg.pack(fill="x", pady=(4, 6))
            bar_bg.create_rectangle(0, 0, int(r["confidence"] * 4), 8,
                                    fill=warna, outline="")

            tk.Label(card, text=f"{r['jumlah_cocok']} dari {r['total_gejala']} gejala cocok",
                     bg="white", fg="#888", font=("Arial", 8),
                     anchor="w").pack(fill="x")

            # list yg pas
            tk.Label(card, text="Gejala cocok:",
                     bg="white", fg="#666", font=("Arial", 8, "bold"),
                     anchor="w").pack(fill="x", pady=(4, 0))
            for g in r["gejala_cocok"]:
                tk.Label(card, text=f"  ✓ {g}",
                         bg="white", fg="#5cb85c", font=("Arial", 8),
                         anchor="w").pack(fill="x")

            # list saran
            tk.Label(card, text="Solusi:",
                     bg="white", fg="#666", font=("Arial", 8, "bold"),
                     anchor="w").pack(fill="x", pady=(4, 0))
            for s in r["solusi"]:
                tk.Label(card, text=f"  • {s}",
                         bg="white", fg="#555", font=("Arial", 8),
                         anchor="w").pack(fill="x")

            # nampilin status
            tk.Label(card, text=f"Tingkat: {r['tingkat']}",
                     bg="white", fg=warna_tingkat,
                     font=("Arial", 8, "bold"),
                     anchor="w").pack(fill="x", pady=(4, 0))

        # pesan peringatan
        tk.Label(scroll_hasil,
                 text="* Hasil diagnosis bersifat referensi, tetap konsultasikan ke bengkel.",
                 bg="#f0f0f0", fg="#aaa", font=("Arial", 8),
                 anchor="w").pack(fill="x", pady=(8, 0))


# run
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiMotor(root)
    root.mainloop()
