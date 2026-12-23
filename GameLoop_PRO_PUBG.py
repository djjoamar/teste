import os
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from datetime import datetime
import shutil

APP_NAME = "GameLoop PRO - PUBG Mobile"
COMMON_PATHS = [
    Path(r"C:\Program Files\TxGameAssistant"),
    Path(r"C:\Program Files\Tencent\手游助手"),
    Path(r"C:\Program Files\GameLoop"),
    Path(r"C:\Program Files (x86)\TxGameAssistant"),
]

RESOLUTIONS = [
    "1920 x 1440 (4:3)",
    "1440 x 1080 (4:3)",
    "1600 x 1200 (4:3)",
    "1920 x 1080 (16:9)",
    "1280 x 960 (4:3)",
]
FPS_OPTIONS = ["60 FPS", "90 FPS", "120 FPS", "Máximo disponível"]

class GameLoopPro:
    def __init__(self, root):
        self.root = root
        root.title(APP_NAME)
        root.geometry("790x650")
        root.minsize(720, 590)
        root.configure(bg="#101827")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#101827", borderwidth=0)
        style.configure("TNotebook.Tab", padding=(16, 9), background="#263449",
                        foreground="white")
        style.map("TNotebook.Tab", background=[("selected", "#167b61")])
        style.configure("TLabel", background="#172438", foreground="#edf3fb",
                        font=("Segoe UI", 10))
        style.configure("Header.TLabel", background="#101827", foreground="white",
                        font=("Segoe UI", 19, "bold"))
        style.configure("Sub.TLabel", background="#101827", foreground="#aebed0",
                        font=("Segoe UI", 10))
        style.configure("TButton", padding=8, font=("Segoe UI", 9, "bold"))
        style.configure("TCombobox", padding=6)

        header = tk.Frame(root, bg="#101827")
        header.pack(fill="x", padx=22, pady=(18, 12))
        ttk.Label(header, text="GAMELOOP PRO", style="Header.TLabel").pack(anchor="w")
        ttk.Label(header, text="PUBG MOBILE  |  Otimização e configuração assistida",
                  style="Sub.TLabel").pack(anchor="w", pady=(3, 0))

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=18, pady=8)

        self.build_setup_tab()
        self.build_mapping_tab()
        self.build_tools_tab()

        footer = tk.Label(root, text="As alterações são orientações: o programa não modifica arquivos do PUBG nem burla o anti-cheat.",
                          bg="#101827", fg="#8fa3b8", font=("Segoe UI", 8))
        footer.pack(pady=(0, 12))

    def panel(self, parent):
        frame = tk.Frame(parent, bg="#172438", padx=18, pady=16)
        frame.pack(fill="x", padx=14, pady=10)
        return frame

    def build_setup_tab(self):
        tab = tk.Frame(self.tabs, bg="#101827")
        self.tabs.add(tab, text="Desempenho e resolução")

        p = self.panel(tab)
        tk.Label(p, text="Perfil recomendado para começar", bg="#172438",
                 fg="#42d6a0", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Label(p, text=("Para Ryzen 7 5700X + RX 580 2048SP: comece com 4 núcleos "
                          "de CPU e 4096 MB de RAM no emulador, se houver memória "
                          "suficiente no computador. Feche programas pesados antes de jogar."),
                 bg="#172438", fg="#edf3fb", wraplength=680, justify="left").pack(anchor="w", pady=8)

        p2 = self.panel(tab)
        tk.Label(p2, text="Resolução do emulador", bg="#172438", fg="white",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.res_var = tk.StringVar(value=RESOLUTIONS[0])
        ttk.Combobox(p2, textvariable=self.res_var, values=RESOLUTIONS,
                     state="readonly", width=34).pack(anchor="w", pady=8)
        tk.Label(p2, text=("1920 x 1440 é uma resolução 4:3. Ela não é a mesma coisa "
                           "que a resolução do monitor; confirme também a proporção "
                           "e a escala nas configurações do GameLoop."),
                 bg="#172438", fg="#b9c8d8", wraplength=680, justify="left").pack(anchor="w")

        p3 = self.panel(tab)
        tk.Label(p3, text="Limite de FPS", bg="#172438", fg="white",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.fps_var = tk.StringVar(value="60 FPS")
        ttk.Combobox(p3, textvariable=self.fps_var, values=FPS_OPTIONS,
                     state="readonly", width=34).pack(anchor="w", pady=8)
        tk.Label(p3, text="Use 60 FPS como ponto inicial. Teste 90/120 somente se essas opções aparecerem no GameLoop e o jogo permanecer estável.",
                 bg="#172438", fg="#b9c8d8", wraplength=680, justify="left").pack(anchor="w")

        ttk.Button(tab, text="Ver instruções para aplicar no GameLoop",
                   command=self.show_apply_steps).pack(anchor="e", padx=18, pady=8)

    def build_mapping_tab(self):
        tab = tk.Frame(self.tabs, bg="#101827")
        self.tabs.add(tab, text="Mapeamento")
        p = self.panel(tab)
        tk.Label(p, text="Ajuste dos controles do PUBG Mobile", bg="#172438",
                 fg="#42d6a0", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        text = (
            "O mapeamento deve ser conferido no editor de teclado do próprio GameLoop "
            "para evitar conflito com atualizações do PUBG Mobile.\n\n"
            "Checklist sugerido:\n"
            "• WASD: movimentação\n"
            "• Mouse: câmera / controle de visão\n"
            "• Botão esquerdo: disparo\n"
            "• Botão direito: mirar (ADS)\n"
            "• Espaço: pular\n"
            "• C: agachar\n"
            "• Z: deitar\n"
            "• R: recarregar\n"
            "• F: interagir / pegar itens\n\n"
            "Confira cada tecla no editor visual do GameLoop e salve o layout. "
            "A posição dos comandos na tela do jogo precisa corresponder aos pontos "
            "de toque configurados no editor."
        )
        tk.Label(p, text=text, bg="#172438", fg="#edf3fb",
                 justify="left", wraplength=680, font=("Segoe UI", 10)).pack(anchor="w", pady=10)
        ttk.Button(tab, text="Abrir GameLoop", command=self.launch_gameloop).pack(
            anchor="e", padx=18, pady=8)

    def build_tools_tab(self):
        tab = tk.Frame(self.tabs, bg="#101827")
        self.tabs.add(tab, text="Ferramentas")
        p = self.panel(tab)
        tk.Label(p, text="Localizar instalação", bg="#172438", fg="white",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.path_label = tk.Label(p, text=self.find_install_text(), bg="#172438",
                                   fg="#b9c8d8", wraplength=680, justify="left")
        self.path_label.pack(anchor="w", pady=8)
        ttk.Button(p, text="Selecionar pasta do GameLoop",
                   command=self.choose_folder).pack(anchor="w", pady=4)
        ttk.Button(p, text="Abrir pasta selecionada",
                   command=self.open_folder).pack(anchor="w", pady=4)
        ttk.Button(p, text="Abrir configurações do Windows (Tela)",
                   command=lambda: self.open_uri("ms-settings:display")).pack(anchor="w", pady=4)
        ttk.Button(p, text="Salvar resumo das minhas escolhas",
                   command=self.save_summary).pack(anchor="w", pady=4)

        p2 = self.panel(tab)
        tk.Label(p2, text="Importante", bg="#172438", fg="#f4c56a",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        tk.Label(p2, text=("Este utilitário não injeta comandos, não altera memória do jogo, "
                           "não desativa proteções e não promete FPS específico. Faça mudanças "
                           "pelas opções oficiais do emulador. Se algo ficar pior, restaure "
                           "as opções anteriores no GameLoop."),
                 bg="#172438", fg="#edf3fb", wraplength=680, justify="left").pack(anchor="w", pady=8)

    def find_install_text(self):
        for path in COMMON_PATHS:
            if path.exists():
                self.install_path = path
                return str(path)
        self.install_path = None
        return "Instalação não encontrada automaticamente. Use 'Selecionar pasta do GameLoop'."

    def choose_folder(self):
        folder = filedialog.askdirectory(title="Selecione a pasta do GameLoop")
        if folder:
            self.install_path = Path(folder)
            self.path_label.config(text=str(self.install_path))

    def open_folder(self):
        if self.install_path and self.install_path.exists():
            os.startfile(str(self.install_path))
        else:
            messagebox.showwarning("Pasta não encontrada", "Selecione a pasta correta do GameLoop.")

    def launch_gameloop(self):
        candidates = []
        if self.install_path:
            candidates += list(self.install_path.glob("AppMarket.exe"))
            candidates += list(self.install_path.glob("AndroidEmulator.exe"))
            candidates += list(self.install_path.glob("*/AppMarket.exe"))
            candidates += list(self.install_path.glob("*/AndroidEmulator.exe"))
        for exe in candidates:
            try:
                subprocess.Popen([str(exe)])
                return
            except Exception:
                pass
        messagebox.showinfo("Abrir GameLoop", "Não encontrei o executável automaticamente. Abra o GameLoop pelo menu Iniciar do Windows.")

    def open_uri(self, uri):
        try:
            os.startfile(uri)
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def show_apply_steps(self):
        messagebox.showinfo(
            "Como aplicar",
            "1. Abra o GameLoop.\n"
            "2. Entre em Configurações > Engine / Motor.\n"
            f"3. Escolha a resolução desejada: {self.res_var.get()}.\n"
            f"4. Ajuste o limite de FPS: {self.fps_var.get()}.\n"
            "5. Comece com qualidade gráfica equilibrada e teste a estabilidade.\n"
            "6. Salve e reinicie o emulador se ele solicitar.\n\n"
            "Os nomes das opções podem variar conforme a versão do GameLoop."
        )

    def save_summary(self):
        target = filedialog.asksaveasfilename(
            title="Salvar resumo", defaultextension=".txt",
            filetypes=[("Arquivo de texto", "*.txt")],
            initialfile="configuracao_gameloop_pubg.txt"
        )
        if not target:
            return
        content = (
            f"{APP_NAME}\n"
            f"Data: {datetime.now():%d/%m/%Y %H:%M}\n"
            f"Resolução escolhida: {self.res_var.get()}\n"
            f"FPS escolhido: {self.fps_var.get()}\n"
            f"Pasta GameLoop: {self.install_path or 'Não selecionada'}\n\n"
            "Aplicar as opções manualmente nas configurações oficiais do GameLoop.\n"
            "Recomendação inicial: 4 núcleos e 4096 MB de RAM, se disponíveis e adequados.\n"
        )
        Path(target).write_text(content, encoding="utf-8")
        messagebox.showinfo("Salvo", "Resumo salvo com sucesso.")

if __name__ == "__main__":
    root = tk.Tk()
    app = GameLoopPro(root)
    root.mainloop()
