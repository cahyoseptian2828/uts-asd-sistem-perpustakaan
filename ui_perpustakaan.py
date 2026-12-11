import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import perpustakaan as lib

BG_CANVAS = "#FAF1EE"
BG_WHITE = "#FFFFFF"
PEACH_CARD = "#FBE5DC"
GRAY_CARD = "#EFECEB"
CORAL_ACCENT = "#E26D5C"
CORAL_CARD = "#F26B5B"
CORAL_HOVER = "#D95B4B"
BLACK_CARD = "#141414"
BLACK_HOVER = "#2B2B30"
TEXT_DARK = "#18181B"
TEXT_MUTED = "#71717A"
BORDER_SOFT = "#EAE2DF"
MINT_BADGE = "#DDF3E4"

ctk.set_appearance_mode("Light")


class AplikasiPerpustakaan(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("PerpustakaanKITA — Sistem Peminjaman Buku")
        self.geometry("1230x745")
        self.minsize(1120, 680)
        self.configure(fg_color=BG_WHITE)

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._atur_style_tabel()
        self._bangun_sidebar()
        self._bangun_area_utama()
        self.pilih_halaman("dashboard")
        self.segarkan_semua()

    def _atur_style_tabel(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Perpus.Treeview",
            background=BG_WHITE,
            foreground=TEXT_DARK,
            fieldbackground=BG_WHITE,
            borderwidth=0,
            rowheight=32,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Perpus.Treeview.Heading",
            background=BG_CANVAS,
            foreground=TEXT_MUTED,
            relief="flat",
            borderwidth=0,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Perpus.Treeview",
            background=[("selected", PEACH_CARD)],
            foreground=[("selected", TEXT_DARK)],
        )

    def _bangun_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=215, fg_color=BG_WHITE, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_rowconfigure(5, weight=1)
        self.sidebar.grid_columnconfigure(0, weight=1)

        # Logo Geometris Minimalis (Sesuai Referensi)
        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.grid(row=0, column=0, padx=26, pady=(30, 32), sticky="w")

        logo_box = ctk.CTkFrame(brand, width=30, height=30, corner_radius=7, fg_color=BLACK_CARD)
        logo_box.pack(side="left", padx=(0, 10))
        logo_box.pack_propagate(False)
        ctk.CTkLabel(
            logo_box,
            text="⊞",
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=16, weight="bold"),
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            brand,
            text="PerpusKITA",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=18, weight="bold"),
        ).pack(side="left")

        # Menu Navigasi Kiri
        self.nav_items = {}
        menus = [
            ("dashboard", "  Dashboard"),
            ("struktur", "  Queue & Stack"),
            ("tambah", "  Tambah Buku"),
        ]
        for idx, (key, label) in enumerate(menus, start=1):
            row_wrap = ctk.CTkFrame(self.sidebar, fg_color="transparent", height=42)
            row_wrap.grid(row=idx, column=0, sticky="ew", pady=4)
            row_wrap.grid_columnconfigure(0, weight=1)

            indikator = ctk.CTkFrame(row_wrap, width=4, height=24, corner_radius=2, fg_color="transparent")
            indikator.place(x=0, rely=0.5, anchor="w")

            btn = ctk.CTkButton(
                row_wrap,
                text=label,
                height=38,
                corner_radius=12,
                anchor="w",
                fg_color="transparent",
                hover_color=BG_CANVAS,
                text_color=TEXT_MUTED,
                font=ctk.CTkFont(size=13, weight="bold"),
                command=lambda k=key: self.pilih_halaman(k),
            )
            btn.grid(row=0, column=0, padx=(18, 16), sticky="ew")
            self.nav_items[key] = (btn, indikator)

        # Info Kapasitas Array Statis di Bawah Sidebar
        footer_info = ctk.CTkFrame(self.sidebar, fg_color=BG_CANVAS, corner_radius=16)
        footer_info.grid(row=6, column=0, padx=20, pady=(10, 24), sticky="ew")
        ctk.CTkLabel(
            footer_info,
            text="UTS ASD • STI-III/A",
            text_color=CORAL_ACCENT,
            font=ctk.CTkFont(size=11, weight="bold"),
        ).pack(anchor="w", padx=14, pady=(12, 2))
        self.lbl_kapasitas_side = ctk.CTkLabel(
            footer_info,
            text="Kapasitas: 15 / 30 Buku",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11),
        )
        self.lbl_kapasitas_side.pack(anchor="w", padx=14, pady=(0, 12))

    def _bangun_area_utama(self):
        self.canvas_shell = ctk.CTkFrame(self, fg_color=BG_CANVAS, corner_radius=28)
        self.canvas_shell.grid(row=0, column=1, sticky="nsew", padx=(0, 14), pady=14)
        self.canvas_shell.grid_columnconfigure(0, weight=1)
        self.canvas_shell.grid_rowconfigure(1, weight=1)

        # Header Atas (Greeting + Profile + Search Bar Pill)
        header = ctk.CTkFrame(self.canvas_shell, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=28, pady=(22, 10))
        header.grid_columnconfigure(0, weight=1)

        top_line = ctk.CTkFrame(header, fg_color="transparent")
        top_line.grid(row=0, column=0, sticky="ew")
        top_line.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            top_line,
            text="Selamat Datang!",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=23, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        prof = ctk.CTkFrame(top_line, fg_color="transparent")
        prof.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(
            prof,
            text="S",
            width=34,
            height=34,
            corner_radius=17,
            fg_color=CORAL_CARD,
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=13, weight="bold"),
        ).pack(side="left", padx=(0, 10))
        ctk.CTkLabel(
            prof,
            text="Septian • Admin Perpus",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12, weight="bold"),
        ).pack(side="left")

        # Search Pill Bar Putih (Sesuai Referensi)
        search_bar = ctk.CTkFrame(header, fg_color=BG_WHITE, corner_radius=20, height=42)
        search_bar.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        search_bar.grid_columnconfigure(0, weight=1)

        self.entry_cari = ctk.CTkEntry(
            search_bar,
            placeholder_text="Cari kode buku (misal: B1) atau judul buku...",
            height=36,
            border_width=0,
            fg_color="transparent",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12),
        )
        self.entry_cari.grid(row=0, column=0, sticky="ew", padx=(16, 8), pady=3)
        self.entry_cari.bind("<Return>", lambda e: self.aksi_cari())

        right_search = ctk.CTkFrame(search_bar, fg_color="transparent")
        right_search.grid(row=0, column=1, sticky="e", padx=8)

        self.opt_cari_mode = ctk.CTkOptionMenu(
            right_search,
            values=["Cari Kode (Sequential & Binary)", "Cari Judul (Sequential)"],
            width=215,
            height=28,
            corner_radius=12,
            fg_color=BG_CANVAS,
            button_color=PEACH_CARD,
            button_hover_color=CORAL_ACCENT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
        )
        self.opt_cari_mode.set("Cari Kode (Sequential & Binary)")
        self.opt_cari_mode.pack(side="left", padx=4)

        ctk.CTkButton(
            right_search,
            text="Cari",
            width=64,
            height=28,
            corner_radius=14,
            fg_color=CORAL_CARD,
            hover_color=CORAL_HOVER,
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.aksi_cari,
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            right_search,
            text="Reset",
            width=58,
            height=28,
            corner_radius=14,
            fg_color=GRAY_CARD,
            hover_color=BORDER_SOFT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.aksi_reset_cari,
        ).pack(side="left", padx=(3, 4))

        # Container Halaman
        self.page_dash = ctk.CTkFrame(self.canvas_shell, fg_color="transparent")
        self.page_struktur = ctk.CTkFrame(self.canvas_shell, fg_color="transparent")
        self.page_tambah = ctk.CTkFrame(self.canvas_shell, fg_color="transparent")

        self._bangun_halaman_dashboard()
        self._bangun_halaman_struktur()
        self._bangun_halaman_tambah()

    def _bangun_halaman_dashboard(self):
        self.page_dash.grid_columnconfigure(0, weight=3)
        self.page_dash.grid_columnconfigure(1, weight=2)
        self.page_dash.grid_rowconfigure(0, weight=1)

        # ==================== KOLOM KIRI (BENTO STATS + KATALOG) ====================
        col_left = ctk.CTkFrame(self.page_dash, fg_color="transparent")
        col_left.grid(row=0, column=0, sticky="nsew", padx=(28, 12), pady=(6, 22))
        col_left.grid_columnconfigure(0, weight=1)
        col_left.grid_rowconfigure(1, weight=1)

        # Kartu 1: Ringkasan Perpustakaan (Grid 2x2 Bento seperti "My Tasks")
        bento_shell = ctk.CTkFrame(col_left, fg_color=BG_WHITE, corner_radius=22)
        bento_shell.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        bento_shell.grid_columnconfigure((0, 1), weight=1)

        b_head = ctk.CTkFrame(bento_shell, fg_color="transparent")
        b_head.grid(row=0, column=0, columnspan=2, sticky="ew", padx=20, pady=(16, 10))
        b_head.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            b_head,
            text="Ringkasan Koleksi",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=0, column=0, sticky="w")
        self.lbl_search_metric = ctk.CTkLabel(
            b_head,
            text="Array Statis • Maks 30",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        )
        self.lbl_search_metric.grid(row=0, column=1, sticky="e")

        self.stat_cards = {}
        specs = [
            ("total", "Total Koleksi", PEACH_CARD, 1, 0),
            ("tersedia", "Buku Tersedia", GRAY_CARD, 1, 1),
            ("dipinjam", "Sedang Dipinjam", GRAY_CARD, 2, 0),
            ("antrean", "Antrean & Riwayat", PEACH_CARD, 2, 1),
        ]
        for key, judul, warna, r, c in specs:
            card = ctk.CTkFrame(bento_shell, fg_color=warna, corner_radius=18, height=84)
            card.grid(
                row=r,
                column=c,
                sticky="ew",
                padx=(20 if c == 0 else 7, 7 if c == 0 else 20),
                pady=(0, 16 if r == 2 else 12),
            )
            card.grid_propagate(False)
            card.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                card,
                text="↗",
                text_color=TEXT_DARK,
                font=ctk.CTkFont(size=14, weight="bold"),
            ).place(relx=0.92, rely=0.22, anchor="center")

            lbl_val = ctk.CTkLabel(
                card,
                text="0",
                text_color=TEXT_DARK,
                font=ctk.CTkFont(size=17, weight="bold"),
            )
            lbl_val.pack(anchor="w", padx=16, pady=(16, 2))

            lbl_sub = ctk.CTkLabel(
                card,
                text=judul,
                text_color=TEXT_MUTED,
                font=ctk.CTkFont(size=11, weight="bold"),
            )
            lbl_sub.pack(anchor="w", padx=16)
            self.stat_cards[key] = (lbl_val, lbl_sub)

        # Kartu 2: Katalog Buku & Sorting (Seperti "Tasks Progress")
        katalog_shell = ctk.CTkFrame(col_left, fg_color=BG_WHITE, corner_radius=22)
        katalog_shell.grid(row=1, column=0, sticky="nsew")
        katalog_shell.grid_columnconfigure(0, weight=1)
        katalog_shell.grid_rowconfigure(1, weight=1)

        k_head = ctk.CTkFrame(katalog_shell, fg_color="transparent")
        k_head.grid(row=0, column=0, sticky="ew", padx=20, pady=(16, 8))
        k_head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            k_head,
            text="Katalog Buku",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        sort_controls = ctk.CTkFrame(k_head, fg_color="transparent")
        sort_controls.grid(row=0, column=1, sticky="e")

        self.opt_sort_key = ctk.CTkOptionMenu(
            sort_controls,
            values=["Kode", "Judul", "Tahun"],
            width=82,
            height=28,
            corner_radius=10,
            fg_color=BG_CANVAS,
            button_color=PEACH_CARD,
            button_hover_color=CORAL_ACCENT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
        )
        self.opt_sort_key.set("Kode")
        self.opt_sort_key.pack(side="left", padx=3)

        self.opt_sort_algo = ctk.CTkOptionMenu(
            sort_controls,
            values=["Bubble Sort", "Selection Sort", "Insertion Sort"],
            width=125,
            height=28,
            corner_radius=10,
            fg_color=BG_CANVAS,
            button_color=PEACH_CARD,
            button_hover_color=CORAL_ACCENT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
        )
        self.opt_sort_algo.set("Bubble Sort")
        self.opt_sort_algo.pack(side="left", padx=3)

        ctk.CTkButton(
            sort_controls,
            text="Urutkan",
            width=74,
            height=28,
            corner_radius=14,
            fg_color=PEACH_CARD,
            hover_color=CORAL_ACCENT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.aksi_urutkan,
        ).pack(side="left", padx=(3, 0))

        self.tree_buku = ttk.Treeview(
            katalog_shell,
            columns=("kode", "judul", "tahun", "status"),
            show="headings",
            style="Perpus.Treeview",
            height=7,
        )
        for col, teks, lebar, pos in [
            ("kode", "Kode", 75, "center"),
            ("judul", "Judul Buku", 265, "w"),
            ("tahun", "Tahun", 75, "center"),
            ("status", "Status Sirkulasi", 165, "center"),
        ]:
            self.tree_buku.heading(col, text=teks)
            self.tree_buku.column(col, width=lebar, anchor=pos)
        self.tree_buku.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 14))
        self.tree_buku.bind("<<TreeviewSelect>>", self.saat_buku_dipilih)

        # ==================== KOLOM KANAN (HIGHLIGHT + PANEL CORAL) ====================
        col_right = ctk.CTkFrame(self.page_dash, fg_color="transparent")
        col_right.grid(row=0, column=1, sticky="nsew", padx=(8, 28), pady=(6, 22))
        col_right.grid_columnconfigure(0, weight=1)
        col_right.grid_rowconfigure(0, weight=1)
        col_right.grid_rowconfigure(1, weight=0)

        # Kartu Kanan Atas: Antrean & Riwayat (Seperti "Client Messages" + Kartu Hitam)
        feed_shell = ctk.CTkFrame(col_right, fg_color=BG_WHITE, corner_radius=22)
        feed_shell.grid(row=0, column=0, sticky="nsew", pady=(0, 14))
        feed_shell.grid_columnconfigure(0, weight=1)

        f_head = ctk.CTkFrame(feed_shell, fg_color="transparent")
        f_head.grid(row=0, column=0, sticky="ew", padx=20, pady=(16, 8))
        f_head.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            f_head,
            text="Status Antrean & Stack",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=16, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        self.lbl_pointer_info = ctk.CTkLabel(
            f_head,
            text="front=0 | top=-1",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11, weight="bold"),
        )
        self.lbl_pointer_info.grid(row=0, column=1, sticky="e")

        # Item 1: Antrean Terdepan (Queue Front)
        row_q = ctk.CTkFrame(feed_shell, fg_color=BG_CANVAS, corner_radius=14)
        row_q.grid(row=1, column=0, sticky="ew", padx=18, pady=(2, 8))
        ctk.CTkLabel(
            row_q,
            text="Q",
            width=32,
            height=32,
            corner_radius=16,
            fg_color=PEACH_CARD,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12, weight="bold"),
        ).pack(side="left", padx=(12, 10), pady=10)
        q_txt = ctk.CTkFrame(row_q, fg_color="transparent")
        q_txt.pack(side="left", fill="x", expand=True, pady=8)
        self.lbl_q_title = ctk.CTkLabel(
            q_txt,
            text="Antrean Terdepan (FIFO)",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.lbl_q_title.pack(anchor="w")
        self.lbl_q_desc = ctk.CTkLabel(
            q_txt,
            text="Belum ada pengantre buku.",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=11),
        )
        self.lbl_q_desc.pack(anchor="w")

        # Item 2: Kartu Sorotan Hitam (TOP Stack / Transaksi Terakhir — gaya Jessica Pearson)
        black_highlight = ctk.CTkFrame(feed_shell, fg_color=BLACK_CARD, corner_radius=16)
        black_highlight.grid(row=2, column=0, sticky="ew", padx=14, pady=4)
        ctk.CTkLabel(
            black_highlight,
            text="TOP",
            width=36,
            height=36,
            corner_radius=18,
            fg_color=CORAL_CARD,
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=10, weight="bold"),
        ).pack(side="left", padx=(14, 12), pady=12)
        st_txt = ctk.CTkFrame(black_highlight, fg_color="transparent")
        st_txt.pack(side="left", fill="x", expand=True, pady=10)
        self.lbl_stack_title = ctk.CTkLabel(
            st_txt,
            text="Riwayat Terakhir (Stack LIFO)",
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=12, weight="bold"),
        )
        self.lbl_stack_title.pack(anchor="w")
        self.lbl_stack_desc = ctk.CTkLabel(
            st_txt,
            text="Belum ada transaksi tercatat.",
            text_color="#D4D4D8",
            font=ctk.CTkFont(size=11),
        )
        self.lbl_stack_desc.pack(anchor="w")

        # Tombol Cepat Proses Antrean & Undo
        quick_btn_row = ctk.CTkFrame(feed_shell, fg_color="transparent")
        quick_btn_row.grid(row=3, column=0, sticky="ew", padx=18, pady=(10, 16))
        quick_btn_row.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(
            quick_btn_row,
            text="Proses Antrean (Dequeue)",
            height=34,
            corner_radius=17,
            fg_color=PEACH_CARD,
            hover_color=CORAL_ACCENT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.aksi_proses_antrean,
        ).grid(row=0, column=0, padx=(0, 5), sticky="ew")

        ctk.CTkButton(
            quick_btn_row,
            text="Undo Transaksi (Pop)",
            height=34,
            corner_radius=17,
            fg_color=GRAY_CARD,
            hover_color=BORDER_SOFT,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.aksi_undo,
        ).grid(row=0, column=1, padx=(5, 0), sticky="ew")

        # Kartu Kanan Bawah: Panel Sirkulasi Coral-Red (Seperti Kartu "Calendar" Merah)
        coral_shell = ctk.CTkFrame(col_right, fg_color=CORAL_CARD, corner_radius=22)
        coral_shell.grid(row=1, column=0, sticky="ew")
        coral_shell.grid_columnconfigure(0, weight=1)

        c_head = ctk.CTkFrame(coral_shell, fg_color="transparent")
        c_head.grid(row=0, column=0, sticky="ew", padx=20, pady=(18, 10))
        c_head.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            c_head,
            text="Sirkulasi Buku",
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=17, weight="bold"),
        ).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(
            c_head,
            text="Pinjam / Kembali",
            text_color="#FFE4DF",
            font=ctk.CTkFont(size=11, weight="bold"),
        ).grid(row=0, column=1, sticky="e")

        self.entry_peminjam = ctk.CTkEntry(
            coral_shell,
            placeholder_text="Nama Peminjam (contoh: Septian)",
            height=38,
            corner_radius=14,
            border_width=0,
            fg_color=BG_WHITE,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12),
        )
        self.entry_peminjam.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 8))

        self.entry_kode_sirkulasi = ctk.CTkEntry(
            coral_shell,
            placeholder_text="Kode Buku (klik tabel atau ketik: B1)",
            height=38,
            corner_radius=14,
            border_width=0,
            fg_color=BG_WHITE,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12),
        )
        self.entry_kode_sirkulasi.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 12))

        c_btns = ctk.CTkFrame(coral_shell, fg_color="transparent")
        c_btns.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 18))
        c_btns.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(
            c_btns,
            text="Ajukan Pinjam",
            height=38,
            corner_radius=19,
            fg_color=BLACK_CARD,
            hover_color=BLACK_HOVER,
            text_color=BG_WHITE,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.aksi_pinjam,
        ).grid(row=0, column=0, padx=(0, 5), sticky="ew")

        ctk.CTkButton(
            c_btns,
            text="Kembalikan",
            height=38,
            corner_radius=19,
            fg_color=BG_WHITE,
            hover_color=PEACH_CARD,
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.aksi_kembalikan,
        ).grid(row=0, column=1, padx=(5, 0), sticky="ew")

    def _bangun_halaman_struktur(self):
        self.page_struktur.grid_columnconfigure((0, 1), weight=1)
        self.page_struktur.grid_rowconfigure(1, weight=1)

        head_st = ctk.CTkFrame(self.page_struktur, fg_color="transparent")
        head_st.grid(row=0, column=0, columnspan=2, sticky="ew", padx=28, pady=(6, 12))
        head_st.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            head_st,
            text="Visualisasi Queue (Circular Array) & Stack (LIFO)",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=18, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        # Card Queue Lengkap
        q_card = ctk.CTkFrame(self.page_struktur, fg_color=BG_WHITE, corner_radius=22)
        q_card.grid(row=1, column=0, sticky="nsew", padx=(28, 10), pady=(0, 22))
        q_card.grid_columnconfigure(0, weight=1)
        q_card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            q_card,
            text="Daftar Antrean Peminjaman (FIFO)",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=20, pady=(18, 8))

        self.tree_queue = ttk.Treeview(
            q_card,
            columns=("urutan", "nama", "kode", "judul"),
            show="headings",
            style="Perpus.Treeview",
        )
        for col, teks, lebar, pos in [
            ("urutan", "Posisi", 95, "center"),
            ("nama", "Nama Pengantre", 145, "w"),
            ("kode", "Kode", 65, "center"),
            ("judul", "Judul Buku", 180, "w"),
        ]:
            self.tree_queue.heading(col, text=teks)
            self.tree_queue.column(col, width=lebar, anchor=pos)
        self.tree_queue.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 12))

        ctk.CTkButton(
            q_card,
            text="Proses Antrean Terdepan (Dequeue)",
            height=38,
            corner_radius=19,
            fg_color=CORAL_CARD,
            hover_color=CORAL_HOVER,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.aksi_proses_antrean,
        ).grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 18))

        # Card Stack Lengkap
        s_card = ctk.CTkFrame(self.page_struktur, fg_color=BG_WHITE, corner_radius=22)
        s_card.grid(row=1, column=1, sticky="nsew", padx=(10, 28), pady=(0, 22))
        s_card.grid_columnconfigure(0, weight=1)
        s_card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            s_card,
            text="Tumpukan Riwayat Transaksi (Stack LIFO)",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=15, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=20, pady=(18, 8))

        self.tree_stack = ttk.Treeview(
            s_card,
            columns=("level", "jenis", "kode", "nama"),
            show="headings",
            style="Perpus.Treeview",
        )
        for col, teks, lebar, pos in [
            ("level", "Posisi Stack", 110, "center"),
            ("jenis", "Transaksi", 95, "center"),
            ("kode", "Kode", 75, "center"),
            ("nama", "Peminjam", 185, "w"),
        ]:
            self.tree_stack.heading(col, text=teks)
            self.tree_stack.column(col, width=lebar, anchor=pos)
        self.tree_stack.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 12))

        ctk.CTkButton(
            s_card,
            text="Batalkan Transaksi Terakhir (Undo / Pop)",
            height=38,
            corner_radius=19,
            fg_color=BLACK_CARD,
            hover_color=BLACK_HOVER,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.aksi_undo,
        ).grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 18))

    def _bangun_halaman_tambah(self):
        self.page_tambah.grid_columnconfigure(0, weight=1)
        card = ctk.CTkFrame(self.page_tambah, fg_color=BG_WHITE, corner_radius=22, width=480)
        card.grid(row=0, column=0, padx=28, pady=12, sticky="n")

        ctk.CTkLabel(
            card,
            text="Tambah Koleksi Buku Baru",
            text_color=TEXT_DARK,
            font=ctk.CTkFont(size=18, weight="bold"),
        ).pack(anchor="w", padx=26, pady=(24, 4))
        ctk.CTkLabel(
            card,
            text="Menambahkan record Buku baru ke dalam array statis (Maks 30 buku).",
            text_color=TEXT_MUTED,
            font=ctk.CTkFont(size=12),
        ).pack(anchor="w", padx=26, pady=(0, 16))

        self.in_kode_baru = ctk.CTkEntry(
            card,
            placeholder_text="Kode Buku (contoh: B16)",
            width=420,
            height=40,
            corner_radius=14,
            fg_color=BG_CANVAS,
            border_width=0,
            text_color=TEXT_DARK,
        )
        self.in_kode_baru.pack(padx=26, pady=6)

        self.in_judul_baru = ctk.CTkEntry(
            card,
            placeholder_text="Judul Buku Lengkap",
            width=420,
            height=40,
            corner_radius=14,
            fg_color=BG_CANVAS,
            border_width=0,
            text_color=TEXT_DARK,
        )
        self.in_judul_baru.pack(padx=26, pady=6)

        self.in_tahun_baru = ctk.CTkEntry(
            card,
            placeholder_text="Tahun Terbit (angka, contoh: 2026)",
            width=420,
            height=40,
            corner_radius=14,
            fg_color=BG_CANVAS,
            border_width=0,
            text_color=TEXT_DARK,
        )
        self.in_tahun_baru.pack(padx=26, pady=6)

        ctk.CTkButton(
            card,
            text="Simpan ke Katalog Perpustakaan",
            width=420,
            height=42,
            corner_radius=21,
            fg_color=CORAL_CARD,
            hover_color=CORAL_HOVER,
            font=ctk.CTkFont(size=13, weight="bold"),
            command=self.aksi_tambah_buku,
        ).pack(padx=26, pady=(16, 26))

    def pilih_halaman(self, nama):
        self.page_dash.grid_forget()
        self.page_struktur.grid_forget()
        self.page_tambah.grid_forget()

        for key, (btn, indikator) in self.nav_items.items():
            if key == nama:
                btn.configure(text_color=CORAL_ACCENT, fg_color=BG_CANVAS)
                indikator.configure(fg_color=CORAL_ACCENT)
            else:
                btn.configure(text_color=TEXT_MUTED, fg_color="transparent")
                indikator.configure(fg_color="transparent")

        if nama == "dashboard":
            self.page_dash.grid(row=1, column=0, sticky="nsew")
        elif nama == "struktur":
            self.page_struktur.grid(row=1, column=0, sticky="nsew")
        else:
            self.page_tambah.grid(row=1, column=0, sticky="nsew")

    def segarkan_semua(self, daftar_kustom=None):
        semua_buku = [lib.buku[i] for i in range(lib.n) if lib.buku[i] is not None]
        dipinjam = sum(1 for b in semua_buku if b.peminjam)
        tersedia = len(semua_buku) - dipinjam

        self.lbl_kapasitas_side.configure(text=f"Kapasitas: {lib.n} / {lib.Maks} Buku")
        self.stat_cards["total"][0].configure(text=f"{lib.n} / {lib.Maks}")
        self.stat_cards["tersedia"][0].configure(text=f"{tersedia} Buku")
        self.stat_cards["dipinjam"][0].configure(text=f"{dipinjam} Buku")
        self.stat_cards["antrean"][0].configure(text=f"{lib.antrean.size()} Q • {lib.riwayat.size()} S")

        # Update Tabel Katalog
        for row in self.tree_buku.get_children():
            self.tree_buku.delete(row)
        sumber = semua_buku if daftar_kustom is None else daftar_kustom
        for b in sumber:
            status = f"Dipinjam ({b.peminjam})" if b.peminjam else "Tersedia"
            self.tree_buku.insert("", tk.END, values=(b.kode, b.judul, b.tahun, status))

        # Update Pointer & Kartu Ringkasan Kanan
        q, s = lib.antrean, lib.riwayat
        self.lbl_pointer_info.configure(text=f"front={q.front} rear={q.rear} | top={s.top}")

        depan_q = q.peek()
        if depan_q:
            self.lbl_q_title.configure(text=f"Antrean #1: {depan_q[0]} ({depan_q[1]})")
            self.lbl_q_desc.configure(text=f"Total {q.size()} orang menunggu dalam Queue FIFO.")
        else:
            self.lbl_q_title.configure(text="Antrean Terdepan (FIFO)")
            self.lbl_q_desc.configure(text="Antrean kosong — buku dapat langsung dipinjam.")

        atas_s = s.peek()
        if atas_s:
            jenis, kode, nama = atas_s
            self.lbl_stack_title.configure(text=f"TOP Stack: {jenis} {kode}")
            self.lbl_stack_desc.configure(text=f"Oleh {nama} (Klik Undo untuk membatalkan)")
        else:
            self.lbl_stack_title.configure(text="Riwayat Terakhir (Stack LIFO)")
            self.lbl_stack_desc.configure(text="Belum ada transaksi tercatat.")

        # Update Tabel Halaman Queue & Stack
        for row in self.tree_queue.get_children():
            self.tree_queue.delete(row)
        for i in range(q.size()):
            item = q.data[(q.front + i) % q.mask]
            if item:
                b_obj = lib.cari_buku(item[1])
                judul = b_obj.judul if b_obj else "-"
                pos = "Front (#1)" if i == 0 else f"Antrean #{i + 1}"
                self.tree_queue.insert("", tk.END, values=(pos, item[0], item[1], judul))

        for row in self.tree_stack.get_children():
            self.tree_stack.delete(row)
        for idx, i in enumerate(range(s.top, -1, -1)):
            item = s.data[i]
            if item:
                lvl = "TOP (Terbaru)" if idx == 0 else f"Level -{idx}"
                self.tree_stack.insert("", tk.END, values=(lvl, item[0], item[1], item[2]))

    def saat_buku_dipilih(self, event):
        sel = self.tree_buku.selection()
        if sel:
            kode = self.tree_buku.item(sel[0], "values")[0]
            self.entry_kode_sirkulasi.delete(0, tk.END)
            self.entry_kode_sirkulasi.insert(0, kode)

    def aksi_cari(self):
        kw = self.entry_cari.get().strip()
        if not kw:
            messagebox.showwarning("Peringatan", "Masukkan kode atau judul buku terlebih dahulu.")
            return

        if "Kode" in self.opt_cari_mode.get():
            kode = kw.upper()
            idx_seq, langkah_seq = lib.sequential_search(lib.buku, lib.n, kode)
            salinan_urut = [lib.buku[i] for i in range(lib.n)]
            lib.insertion_sort(salinan_urut, lib.n, lambda b: b.kode)
            _, langkah_bin = lib.binary_search(salinan_urut, lib.n, kode)

            self.lbl_search_metric.configure(
                text=f"Sequential: {langkah_seq} langkah | Binary: {langkah_bin} langkah"
            )
            if idx_seq != -1:
                self.segarkan_semua([lib.buku[idx_seq]])
            else:
                self.segarkan_semua([])
                messagebox.showinfo("Tidak Ditemukan", f"Buku dengan kode '{kode}' tidak ditemukan.")
        else:
            hasil = [
                lib.buku[i]
                for i in range(lib.n)
                if lib.buku[i] and kw.lower() in lib.buku[i].judul.lower()
            ]
            self.lbl_search_metric.configure(text=f"Ditemukan {len(hasil)} buku")
            self.segarkan_semua(hasil)

    def aksi_reset_cari(self):
        self.entry_cari.delete(0, tk.END)
        self.lbl_search_metric.configure(text="Array Statis • Maks 30")
        self.segarkan_semua()

    def aksi_urutkan(self):
        p_kunci = self.opt_sort_key.get()
        p_algo = self.opt_sort_algo.get()
        kunci_map = {
            "Kode": lambda b: b.kode,
            "Judul": lambda b: b.judul.lower(),
            "Tahun": lambda b: b.tahun,
        }
        algo_map = {
            "Bubble Sort": lib.bubble_sort,
            "Selection Sort": lib.selection_sort,
            "Insertion Sort": lib.insertion_sort,
        }
        banding, tukar = algo_map[p_algo](lib.buku, lib.n, kunci_map[p_kunci], jejak=False)
        self.lbl_search_metric.configure(text=f"{p_algo}: {banding} banding / {tukar} tukar")
        self.segarkan_semua()

    def aksi_pinjam(self):
        nama = self.entry_peminjam.get().strip()
        kode = self.entry_kode_sirkulasi.get().strip().upper()
        b = lib.cari_buku(kode)
        if not nama or not b:
            messagebox.showwarning("Input Tidak Valid", "Pastikan Nama Peminjam dan Kode Buku valid.")
            return

        if not b.peminjam:
            b.peminjam = nama
            lib.riwayat.push(("Pinjam", b.kode, nama))
            self.entry_peminjam.delete(0, tk.END)
            self.segarkan_semua()
            messagebox.showinfo("Berhasil", f"Buku '{b.judul}' ({b.kode}) dipinjam oleh {nama}.")
        else:
            if lib.antrean.enqueue((nama, kode)):
                self.entry_peminjam.delete(0, tk.END)
                self.segarkan_semua()
                messagebox.showinfo(
                    "Masuk Antrean (FIFO)",
                    f"Buku '{b.judul}' sedang dipinjam oleh {b.peminjam}.\n"
                    f"{nama} masuk antrean nomor {lib.antrean.size()}.",
                )
            else:
                messagebox.showerror("Antrean Penuh", "Kapasitas Queue (10 orang) sudah penuh.")

    def aksi_proses_antrean(self):
        data = lib.antrean.peek()
        if data is None:
            messagebox.showinfo("Antrean Kosong", "Tidak ada peminjam di dalam antrean.")
            return

        nama, kode = data
        b = lib.cari_buku(kode)
        if not b:
            lib.antrean.dequeue()
            self.segarkan_semua()
            messagebox.showerror("Error", f"Buku kode {kode} tidak ditemukan.")
            return

        if b.peminjam:
            messagebox.showwarning(
                "Menunggu Pengembalian",
                f"Buku '{b.judul}' ({b.kode}) masih dipinjam oleh {b.peminjam}.\n"
                f"Giliran {nama} tetap berada di posisi terdepan antrean.",
            )
            return

        lib.antrean.dequeue()
        b.peminjam = nama
        lib.riwayat.push(("Pinjam", b.kode, nama))
        self.segarkan_semua()
        messagebox.showinfo("Antrean Diproses", f"Giliran terpenuhi! '{b.judul}' sekarang dipinjam oleh {nama}.")

    def aksi_kembalikan(self):
        kode = self.entry_kode_sirkulasi.get().strip().upper()
        b = lib.cari_buku(kode)
        if not b or not b.peminjam:
            messagebox.showwarning("Gagal", "Kode buku tidak ditemukan atau buku sedang tidak dipinjam.")
            return

        peminjam_lama = b.peminjam
        lib.riwayat.push(("Kembali", b.kode, peminjam_lama))
        b.peminjam = ""
        self.segarkan_semua()
        messagebox.showinfo("Dikembalikan", f"Buku '{b.judul}' ({b.kode}) telah dikembalikan oleh {peminjam_lama}.")

    def aksi_undo(self):
        data = lib.riwayat.pop()
        if data is None:
            messagebox.showinfo("Riwayat Kosong", "Belum ada transaksi yang bisa dibatalkan.")
            return

        jenis, kode, nama = data
        b = lib.cari_buku(kode)
        if b:
            b.peminjam = "" if jenis == "Pinjam" else nama
        self.segarkan_semua()
        messagebox.showinfo("Undo Berhasil", f"Transaksi '{jenis} {kode} oleh {nama}' berhasil dibatalkan.")

    def aksi_tambah_buku(self):
        if lib.n >= lib.Maks:
            messagebox.showerror("Rak Penuh", f"Kapasitas array statis ({lib.Maks} buku) sudah penuh.")
            return

        kode = self.in_kode_baru.get().strip().upper()
        judul = self.in_judul_baru.get().strip()
        tahun = self.in_tahun_baru.get().strip()

        if not kode or lib.cari_buku(kode):
            messagebox.showwarning("Kode Tidak Valid", "Kode buku kosong atau sudah terdaftar.")
            return
        if not judul or not tahun.isdigit():
            messagebox.showwarning("Input Salah", "Judul wajib diisi dan Tahun harus berupa angka.")
            return

        lib.buku[lib.n] = lib.Buku(kode, judul, int(tahun))
        lib.n += 1
        for entry in (self.in_kode_baru, self.in_judul_baru, self.in_tahun_baru):
            entry.delete(0, tk.END)
        self.segarkan_semua()
        self.pilih_halaman("dashboard")
        messagebox.showinfo("Berhasil", f"Buku '{judul}' ({kode}) berhasil ditambahkan.")


if __name__ == "__main__":
    app = AplikasiPerpustakaan()
    app.mainloop()