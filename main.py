"""
ConverInk - Applicazione Desktop
=============================================
Applicazione GUI basata su tkinter che utilizza la libreria 'markitdown'
di Microsoft per convertire vari formati di file in Markdown.

Autore: Gabriele Renzi
Licenza: MIT
Dipendenze: markitdown (MIT - Copyright (c) Microsoft Corporation), tkinter

This project is not affiliated with, endorsed, or sponsored by
Microsoft Corporation. MarkItDown is a trademark of Microsoft Corporation.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
import sys


class MarkItDownApp:
    """Classe principale dell'applicazione ConverInk."""

    # Formati di file supportati da markitdown per il dialogo di selezione
    FORMATI_SUPPORTATI = [
        ("Tutti i file supportati",
         "*.pdf *.docx *.pptx *.xlsx *.xls *.html *.htm *.txt *.csv "
         "*.json *.xml *.zip *.epub *.md *.rst *.rtf *.jpg *.jpeg *.png "
         "*.gif *.bmp *.tiff *.tif *.webp *.wav *.mp3"),
        ("Documenti PDF", "*.pdf"),
        ("Documenti Word", "*.docx"),
        ("Presentazioni PowerPoint", "*.pptx"),
        ("Fogli Excel", "*.xlsx *.xls"),
        ("File HTML", "*.html *.htm"),
        ("File di testo", "*.txt *.csv *.json *.xml *.md *.rst *.rtf"),
        ("Immagini", "*.jpg *.jpeg *.png *.gif *.bmp *.tiff *.tif *.webp"),
        ("File audio", "*.wav *.mp3"),
        ("Archivi ZIP", "*.zip"),
        ("eBook EPUB", "*.epub"),
        ("Tutti i file", "*.*"),
    ]

    # Palette colori per il tema scuro moderno
    COLORI = {
        "sfondo":          "#1e1e2e",   # Sfondo principale
        "sfondo_chiaro":   "#2a2a3d",   # Sfondo pannelli / area testo
        "sfondo_input":    "#313145",   # Sfondo campi di input
        "accento":         "#7c3aed",   # Viola accento primario
        "accento_hover":   "#6d28d9",   # Viola hover
        "accento_green":   "#10b981",   # Verde successo
        "accento_green_h": "#059669",   # Verde hover
        "testo":           "#e2e8f0",   # Testo principale
        "testo_scuro":     "#94a3b8",   # Testo secondario
        "bordo":           "#3f3f5c",   # Bordi
        "errore":          "#ef4444",   # Rosso errore
        "warning":         "#f59e0b",   # Giallo attenzione
    }

    def __init__(self, root: tk.Tk):
        """
        Inizializza l'applicazione: configura la finestra principale,
        crea i widget e imposta il layout.
        """
        self.root = root
        self.percorso_file = None       # Percorso del file selezionato
        self.risultato_markdown = None  # Risultato della conversione

        # Configurazione della finestra principale
        self._configura_finestra()

        # Configurazione dello stile ttk
        self._configura_stile()

        # Creazione dei widget dell'interfaccia
        self._crea_header()
        self._crea_sezione_file()
        self._crea_sezione_anteprima()
        self._crea_barra_stato()

        # Applica effetti hover ai pulsanti
        self._applica_hover_pulsanti()

    # ─── Configurazione finestra ────────────────────────────────────

    def _configura_finestra(self):
        """Imposta le proprietà della finestra principale, incluso il tema scuro Windows DWM."""
        self.root.title("ConverInk")
        self.root.geometry("900x700")
        self.root.minsize(700, 550)
        self.root.configure(bg=self.COLORI["sfondo"])

        # Centra la finestra sullo schermo
        self.root.update_idletasks()
        larghezza = 900
        altezza = 700
        x = (self.root.winfo_screenwidth() // 2) - (larghezza // 2)
        y = (self.root.winfo_screenheight() // 2) - (altezza // 2)
        self.root.geometry(f"{larghezza}x{altezza}+{x}+{y}")

        # Imposta l'icona della finestra (supporta l'esecuzione standalone da exe PyInstaller)
        try:
            if hasattr(sys, '_MEIPASS'):
                percorso_icona = os.path.join(sys._MEIPASS, 'icon.ico')
            else:
                percorso_icona = 'icon.ico'
            
            if os.path.exists(percorso_icona):
                self.root.iconbitmap(percorso_icona)
        except Exception as e:
            print(f"Impossibile impostare l'icona: {e}")

        # Applica lo stile scuro e colori personalizzati alla barra del titolo su Windows 10/11
        self._applica_tema_finestra_windows()

    def _applica_tema_finestra_windows(self):
        """Applica il tema scuro e personalizza i colori del bordo e del titolo su Windows."""
        if os.name != 'nt':
            return
        
        try:
            import ctypes
            self.root.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
            if not hwnd:
                hwnd = self.root.winfo_id()
            
            # Forza Immersive Dark Mode (Windows 10 build 1903+)
            for attr in (20, 19):
                try:
                    ctypes.windll.dwmapi.DwmSetWindowAttribute(
                        hwnd,
                        attr,
                        ctypes.byref(ctypes.c_int(1)),
                        ctypes.sizeof(ctypes.c_int)
                    )
                except Exception:
                    pass
            
            # Colore barra del titolo: #1e1e2e -> BGR: 0x002e1e1e (Windows 11+)
            color_bg = ctypes.c_int(0x002e1e1e)
            try:
                ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 35, ctypes.byref(color_bg), ctypes.sizeof(color_bg))
            except Exception:
                pass
                
            # Colore testo barra del titolo: #e2e8f0 -> BGR: 0x00f0e8e2 (Windows 11+)
            color_text = ctypes.c_int(0x00f0e8e2)
            try:
                ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 36, ctypes.byref(color_text), ctypes.sizeof(color_text))
            except Exception:
                pass

            # Colore bordo della finestra: #7c3aed -> BGR: 0x00ed3a7c (Windows 11+)
            color_border = ctypes.c_int(0x00ed3a7c)
            try:
                ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 34, ctypes.byref(color_border), ctypes.sizeof(color_border))
            except Exception:
                pass
        except Exception as e:
            print(f"Errore nell'applicazione dello stile DWM: {e}")

    def _configura_stile(self):
        """Configura gli stili personalizzati per i widget ttk, inclusa la scrollbar."""
        self.stile = ttk.Style()
        self.stile.theme_use("clam")

        # Stile per i frame
        self.stile.configure(
            "App.TFrame",
            background=self.COLORI["sfondo"],
        )
        self.stile.configure(
            "Card.TFrame",
            background=self.COLORI["sfondo_chiaro"],
            relief="flat",
        )

        # Stile per le etichette
        self.stile.configure(
            "App.TLabel",
            background=self.COLORI["sfondo"],
            foreground=self.COLORI["testo"],
            font=("Segoe UI", 10),
        )
        self.stile.configure(
            "Title.TLabel",
            background=self.COLORI["sfondo"],
            foreground=self.COLORI["testo"],
            font=("Segoe UI", 20, "bold"),
        )
        self.stile.configure(
            "Subtitle.TLabel",
            background=self.COLORI["sfondo"],
            foreground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10),
        )
        self.stile.configure(
            "FilePath.TLabel",
            background=self.COLORI["sfondo_input"],
            foreground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 9),
            padding=(10, 8),
        )
        self.stile.configure(
            "Status.TLabel",
            background=self.COLORI["sfondo_chiaro"],
            foreground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 9),
            padding=(12, 6),
        )

        # Stile per la Scrollbar personalizzata scura
        self.stile.layout('TScrollbar', [
            ('Scrollbar.trough', {
                'children': [
                    ('Scrollbar.thumb', {'expand': '1', 'sticky': 'nswe'})
                ],
                'sticky': 'ns'
            })
        ])
        self.stile.configure(
            "TScrollbar",
            troughcolor=self.COLORI["sfondo"],
            background=self.COLORI["bordo"],
            bordercolor=self.COLORI["sfondo"],
            arrowcolor=self.COLORI["testo_scuro"],
            relief="flat",
            borderwidth=0,
        )
        self.stile.map(
            "TScrollbar",
            background=[("active", self.COLORI["accento"]), ("disabled", self.COLORI["sfondo_input"])]
        )

    # ─── Creazione widget ───────────────────────────────────────────

    def _crea_header(self):
        """Crea l'intestazione dell'applicazione con titolo e descrizione."""
        frame_header = ttk.Frame(self.root, style="App.TFrame")
        frame_header.pack(fill=tk.X, padx=30, pady=(25, 5))

        # Icona + Titolo
        titolo = ttk.Label(
            frame_header,
            text="📝  ConverInk",
            style="Title.TLabel",
        )
        titolo.pack(anchor=tk.W)

        # Sottotitolo
        sottotitolo = ttk.Label(
            frame_header,
            text="Converti PDF, DOCX, PPTX, XLSX, HTML e altri formati in Markdown",
            style="Subtitle.TLabel",
        )
        sottotitolo.pack(anchor=tk.W, pady=(2, 0))

        # Linea separatrice decorativa
        separatore = tk.Frame(
            self.root,
            height=2,
            bg=self.COLORI["accento"],
        )
        separatore.pack(fill=tk.X, padx=30, pady=(12, 0))

    def _crea_sezione_file(self):
        """Crea la sezione di selezione file con pulsanti di azione."""
        frame_file = ttk.Frame(self.root, style="App.TFrame")
        frame_file.pack(fill=tk.X, padx=30, pady=(18, 0))

        # Riga superiore: percorso file + pulsante seleziona
        riga_selezione = ttk.Frame(frame_file, style="App.TFrame")
        riga_selezione.pack(fill=tk.X)

        # Etichetta percorso file (simula un campo di input)
        self.label_percorso = tk.Label(
            riga_selezione,
            text="  Nessun file selezionato...",
            bg=self.COLORI["sfondo_input"],
            fg=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10),
            anchor=tk.W,
            padx=12,
            pady=10,
            relief="flat",
            cursor="arrow",
        )
        self.label_percorso.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Pulsante "Seleziona File"
        self.btn_seleziona = tk.Button(
            riga_selezione,
            text="📂  Seleziona File",
            command=self._seleziona_file,
            bg=self.COLORI["accento"],
            fg="white",
            activebackground=self.COLORI["accento_hover"],
            activeforeground="white",
            disabledforeground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=8,
            bd=0,
        )
        self.btn_seleziona.pack(side=tk.RIGHT, padx=(10, 0))

        # Riga pulsanti azione
        riga_azioni = ttk.Frame(frame_file, style="App.TFrame")
        riga_azioni.pack(fill=tk.X, pady=(12, 0))

        # Pulsante "Converti in Markdown"
        self.btn_converti = tk.Button(
            riga_azioni,
            text="⚡  Converti in Markdown",
            command=self._avvia_conversione,
            bg=self.COLORI["accento"],
            fg="white",
            activebackground=self.COLORI["accento_hover"],
            activeforeground="white",
            disabledforeground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=8,
            bd=0,
        )
        self.btn_converti.pack(side=tk.LEFT)

        # Pulsante "Salva Markdown"
        self.btn_salva = tk.Button(
            riga_azioni,
            text="💾  Salva Markdown",
            command=self._salva_markdown,
            bg=self.COLORI["accento_green"],
            fg="white",
            activebackground=self.COLORI["accento_green_h"],
            activeforeground="white",
            disabledforeground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=8,
            bd=0,
            state=tk.DISABLED,
        )
        self.btn_salva.pack(side=tk.LEFT, padx=(10, 0))

        # Pulsante "Cancella" (reset)
        self.btn_cancella = tk.Button(
            riga_azioni,
            text="🗑  Cancella",
            command=self._cancella_tutto,
            bg=self.COLORI["bordo"],
            fg=self.COLORI["testo_scuro"],
            activebackground=self.COLORI["sfondo_input"],
            activeforeground=self.COLORI["testo"],
            disabledforeground=self.COLORI["testo_scuro"],
            font=("Segoe UI", 10),
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=8,
            bd=0,
        )
        self.btn_cancella.pack(side=tk.RIGHT)

    def _crea_sezione_anteprima(self):
        """Crea l'area di anteprima del Markdown con scrollbar scura personalizzata."""
        frame_anteprima = ttk.Frame(self.root, style="App.TFrame")
        frame_anteprima.pack(fill=tk.BOTH, expand=True, padx=30, pady=(18, 0))

        # Etichetta sezione
        label_anteprima = ttk.Label(
            frame_anteprima,
            text="Anteprima Markdown",
            style="App.TLabel",
        )
        label_anteprima.pack(anchor=tk.W, pady=(0, 6))

        # Container frame per allineare area di testo e scrollbar
        frame_testo_container = ttk.Frame(frame_anteprima, style="App.TFrame")
        frame_testo_container.pack(fill=tk.BOTH, expand=True)

        # Scrollbar con tema scuro
        scrollbar = ttk.Scrollbar(frame_testo_container, style="TScrollbar")
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Area di testo flat
        self.area_testo = tk.Text(
            frame_testo_container,
            wrap=tk.WORD,
            bg=self.COLORI["sfondo_input"],
            fg=self.COLORI["testo"],
            insertbackground=self.COLORI["testo"],
            selectbackground=self.COLORI["accento"],
            selectforeground="white",
            font=("Consolas", 10),
            relief="flat",
            padx=14,
            pady=12,
            state=tk.DISABLED,
            bd=0,
            highlightthickness=1,
            highlightbackground=self.COLORI["bordo"],
            highlightcolor=self.COLORI["accento"],
            yscrollcommand=scrollbar.set
        )
        self.area_testo.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        scrollbar.config(command=self.area_testo.yview)

    def _crea_barra_stato(self):
        """Crea la barra di stato in basso nella finestra."""
        frame_stato = tk.Frame(
            self.root,
            bg=self.COLORI["sfondo_chiaro"],
            height=36,
        )
        frame_stato.pack(fill=tk.X, side=tk.BOTTOM, pady=(12, 0))

        self.label_stato = tk.Label(
            frame_stato,
            text="  ⏳  In attesa di un file...",
            bg=self.COLORI["sfondo_chiaro"],
            fg=self.COLORI["testo_scuro"],
            font=("Segoe UI", 9),
            anchor=tk.W,
            padx=12,
            pady=6,
        )
        self.label_stato.pack(fill=tk.X)

    def _aggiungi_hover(self, bottone, colore_normal, colore_hover):
        """Aggiunge l'effetto hover al pulsante se abilitato."""
        def al_passaggio(event):
            if bottone["state"] != tk.DISABLED:
                bottone.config(bg=colore_hover)
                
        def all_uscita(event):
            if bottone["state"] != tk.DISABLED:
                bottone.config(bg=colore_normal)
                
        bottone.bind("<Enter>", al_passaggio)
        bottone.bind("<Leave>", all_uscita)

    def _applica_hover_pulsanti(self):
        """Configura gli effetti hover per tutti i pulsanti dell'app."""
        self._aggiungi_hover(self.btn_seleziona, self.COLORI["accento"], self.COLORI["accento_hover"])
        self._aggiungi_hover(self.btn_converti, self.COLORI["accento"], self.COLORI["accento_hover"])
        self._aggiungi_hover(self.btn_salva, self.COLORI["accento_green"], self.COLORI["accento_green_h"])
        self._aggiungi_hover(self.btn_cancella, self.COLORI["bordo"], self.COLORI["sfondo_input"])

    # ─── Logica applicativa ─────────────────────────────────────────

    def _aggiorna_stato(self, messaggio: str, colore: str = None):
        """
        Aggiorna il testo e il colore della barra di stato.

        Args:
            messaggio: Il messaggio da visualizzare.
            colore: Il colore del testo (opzionale, usa il colore secondario di default).
        """
        if colore is None:
            colore = self.COLORI["testo_scuro"]
        self.label_stato.config(text=f"  {messaggio}", fg=colore)

    def _seleziona_file(self):
        """
        Apre il dialogo di selezione file e aggiorna l'interfaccia
        con il percorso del file scelto.
        """
        percorso = filedialog.askopenfilename(
            title="Seleziona un file da convertire",
            filetypes=self.FORMATI_SUPPORTATI,
        )

        if percorso:
            self.percorso_file = percorso
            # Mostra il nome del file con il percorso abbreviato
            nome_file = os.path.basename(percorso)
            cartella = os.path.dirname(percorso)
            # Abbrevia il percorso se troppo lungo
            if len(cartella) > 50:
                cartella = "..." + cartella[-47:]
            testo_percorso = f"  📄  {nome_file}   ({cartella})"
            self.label_percorso.config(
                text=testo_percorso,
                fg=self.COLORI["testo"],
            )
            self._aggiorna_stato(
                f"✅  File selezionato: {nome_file}",
                self.COLORI["accento_green"],
            )

    def _avvia_conversione(self):
        """
        Avvia la conversione del file in un thread separato
        per non bloccare l'interfaccia grafica.
        """
        if not self.percorso_file:
            messagebox.showwarning(
                "Nessun file selezionato",
                "Per favore, seleziona un file prima di avviare la conversione.",
            )
            return

        # Disabilita i pulsanti durante la conversione
        self.btn_converti.config(state=tk.DISABLED)
        self.btn_seleziona.config(state=tk.DISABLED)
        self.btn_salva.config(state=tk.DISABLED)

        # Pulisci l'area di testo
        self.area_testo.config(state=tk.NORMAL)
        self.area_testo.delete("1.0", tk.END)
        self.area_testo.insert(tk.END, "Conversione in corso, attendere...")
        self.area_testo.config(state=tk.DISABLED)

        self._aggiorna_stato(
            "⏳  Conversione in corso...",
            self.COLORI["warning"],
        )

        # Avvia la conversione in un thread separato
        thread = threading.Thread(
            target=self._esegui_conversione,
            daemon=True,
        )
        thread.start()

    def _esegui_conversione(self):
        """
        Esegue la conversione effettiva del file in Markdown.
        Questo metodo viene eseguito in un thread separato.
        """
        try:
            # Importa markitdown qui per gestire l'errore se non è installato
            from markitdown import MarkItDown

            # Crea l'istanza di MarkItDown e converte il file
            convertitore = MarkItDown()
            risultato = convertitore.convert(self.percorso_file)

            # Salva il risultato e aggiorna l'interfaccia nel thread principale
            self.risultato_markdown = risultato.text_content
            self.root.after(0, self._conversione_completata)

        except ImportError:
            self.root.after(
                0,
                self._conversione_fallita,
                "La libreria 'markitdown' non è installata.\n\n"
                "Installa con: pip install markitdown",
            )
        except Exception as e:
            self.root.after(
                0,
                self._conversione_fallita,
                f"Errore durante la conversione:\n\n{str(e)}",
            )

    def _conversione_completata(self):
        """
        Callback eseguito nel thread principale quando la conversione
        è terminata con successo.
        """
        # Mostra il risultato nell'area di testo
        self.area_testo.config(state=tk.NORMAL)
        self.area_testo.delete("1.0", tk.END)
        self.area_testo.insert(tk.END, self.risultato_markdown)
        self.area_testo.config(state=tk.DISABLED)

        # Riabilita i pulsanti
        self.btn_converti.config(state=tk.NORMAL)
        self.btn_seleziona.config(state=tk.NORMAL)
        self.btn_salva.config(state=tk.NORMAL)

        nome_file = os.path.basename(self.percorso_file)
        self._aggiorna_stato(
            f"✅  Conversione completata: {nome_file}",
            self.COLORI["accento_green"],
        )

    def _conversione_fallita(self, messaggio_errore: str):
        """
        Callback eseguito nel thread principale quando la conversione
        è fallita.

        Args:
            messaggio_errore: Il messaggio di errore da mostrare all'utente.
        """
        # Pulisci l'area di testo
        self.area_testo.config(state=tk.NORMAL)
        self.area_testo.delete("1.0", tk.END)
        self.area_testo.config(state=tk.DISABLED)

        # Riabilita i pulsanti
        self.btn_converti.config(state=tk.NORMAL)
        self.btn_seleziona.config(state=tk.NORMAL)

        # Mostra il messaggio di errore
        messagebox.showerror("Errore di conversione", messaggio_errore)
        self._aggiorna_stato(
            "❌  Conversione fallita. Riprova con un altro file.",
            self.COLORI["errore"],
        )

    def _salva_markdown(self):
        """
        Apre un dialogo per salvare il risultato della conversione
        in un file .md.
        """
        if not self.risultato_markdown:
            messagebox.showinfo(
                "Nessun contenuto",
                "Non c'è nessun contenuto Markdown da salvare.\n"
                "Esegui prima una conversione.",
            )
            return

        # Proponi un nome di default basato sul file originale
        nome_default = "output.md"
        if self.percorso_file:
            base = os.path.splitext(os.path.basename(self.percorso_file))[0]
            nome_default = f"{base}.md"

        percorso_salvataggio = filedialog.asksaveasfilename(
            title="Salva file Markdown",
            defaultextension=".md",
            initialfile=nome_default,
            filetypes=[
                ("File Markdown", "*.md"),
                ("File di testo", "*.txt"),
                ("Tutti i file", "*.*"),
            ],
        )

        if percorso_salvataggio:
            try:
                with open(percorso_salvataggio, "w", encoding="utf-8") as f:
                    f.write(self.risultato_markdown)

                self._aggiorna_stato(
                    f"💾  File salvato: {os.path.basename(percorso_salvataggio)}",
                    self.COLORI["accento_green"],
                )
                messagebox.showinfo(
                    "Salvataggio completato",
                    f"Il file è stato salvato con successo in:\n\n"
                    f"{percorso_salvataggio}",
                )
            except Exception as e:
                messagebox.showerror(
                    "Errore di salvataggio",
                    f"Impossibile salvare il file:\n\n{str(e)}",
                )
                self._aggiorna_stato(
                    "❌  Errore durante il salvataggio.",
                    self.COLORI["errore"],
                )

    def _cancella_tutto(self):
        """Resetta l'interfaccia allo stato iniziale."""
        self.percorso_file = None
        self.risultato_markdown = None

        # Resetta l'etichetta del percorso
        self.label_percorso.config(
            text="  Nessun file selezionato...",
            fg=self.COLORI["testo_scuro"],
        )

        # Pulisci l'area di testo
        self.area_testo.config(state=tk.NORMAL)
        self.area_testo.delete("1.0", tk.END)
        self.area_testo.config(state=tk.DISABLED)

        # Disabilita il pulsante salva
        self.btn_salva.config(state=tk.DISABLED)

        # Aggiorna lo stato
        self._aggiorna_stato("⏳  In attesa di un file...")


# ─── Punto di ingresso dell'applicazione ────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = MarkItDownApp(root)
    root.mainloop()
