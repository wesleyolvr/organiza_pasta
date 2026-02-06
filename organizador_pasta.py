import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class OrganizadorPasta:
    def __init__(self, root):
        self.root = root
        self.root.title("Organizador de Pastas")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        
        # Configuração de cores
        self.root.configure(bg="#f0f0f0")
        
        # Tipos de arquivos e suas pastas
        self.categorias = {
            "PDFs": [".pdf"],
            "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
            "Vídeos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
            "Instaladores": [".exe", ".msi", ".deb", ".rpm", ".dmg", ".pkg"],
            "Documentos": [".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx"],
            "Músicas": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
            "Arquivos Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "Código": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json", ".xml"],
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        # Título
        titulo = tk.Label(
            self.root,
            text="📁 Organizador de Pastas",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        titulo.pack(pady=20)
        
        # Descrição
        descricao = tk.Label(
            self.root,
            text="Organize seus arquivos automaticamente por tipo",
            font=("Arial", 10),
            bg="#f0f0f0",
            fg="#666"
        )
        descricao.pack(pady=5)
        
        # Frame para o botão
        frame_botao = tk.Frame(self.root, bg="#f0f0f0")
        frame_botao.pack(pady=30)
        
        # Botão para escolher pasta
        self.botao_escolher = tk.Button(
            frame_botao,
            text="📂 Escolher Pasta para Organizar",
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            activebackground="#45a049",
            activeforeground="white",
            relief=tk.RAISED,
            borderwidth=2,
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.escolher_pasta
        )
        self.botao_escolher.pack()
        
        # Barra de progresso
        self.progresso = ttk.Progressbar(
            self.root,
            mode='indeterminate',
            length=400
        )
        self.progresso.pack(pady=20)
        
        # Label de status
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 9),
            bg="#f0f0f0",
            fg="#333"
        )
        self.status_label.pack(pady=10)
    
    def escolher_pasta(self):
        """Abre diálogo para escolher a pasta"""
        pasta = filedialog.askdirectory(title="Escolha a pasta para organizar")
        
        if pasta:
            self.organizar_pasta(pasta)
    
    def organizar_pasta(self, caminho_pasta):
        """Organiza os arquivos da pasta selecionada"""
        try:
            self.botao_escolher.config(state="disabled")
            self.progresso.start()
            self.status_label.config(text="Organizando arquivos...")
            self.root.update()
            
            pasta = Path(caminho_pasta)
            arquivos_movidos = 0
            
            # Itera apenas pelos arquivos na pasta raiz (não recursivo)
            for item in pasta.iterdir():
                # Ignora se for uma pasta
                if item.is_dir():
                    continue
                
                # Obtém a extensão do arquivo
                extensao = item.suffix.lower()
                
                # Encontra a categoria do arquivo
                categoria_encontrada = None
                for categoria, extensoes in self.categorias.items():
                    if extensao in extensoes:
                        categoria_encontrada = categoria
                        break
                
                # Se não encontrou categoria, coloca em "Outros"
                if not categoria_encontrada:
                    categoria_encontrada = "Outros"
                
                # Cria a pasta da categoria se não existir
                pasta_categoria = pasta / categoria_encontrada
                pasta_categoria.mkdir(exist_ok=True)
                
                # Move o arquivo para a pasta da categoria
                destino = pasta_categoria / item.name
                
                # Se já existe um arquivo com o mesmo nome, adiciona número
                contador = 1
                while destino.exists():
                    nome_base = item.stem
                    novo_nome = f"{nome_base}_{contador}{item.suffix}"
                    destino = pasta_categoria / novo_nome
                    contador += 1
                
                shutil.move(str(item), str(destino))
                arquivos_movidos += 1
            
            self.progresso.stop()
            self.status_label.config(
                text=f"✅ Organização concluída! {arquivos_movidos} arquivo(s) organizado(s).",
                fg="#4CAF50"
            )
            messagebox.showinfo(
                "Sucesso!",
                f"Organização concluída!\n\n{arquivos_movidos} arquivo(s) foram organizados na pasta:\n{caminho_pasta}"
            )
            
        except Exception as e:
            self.progresso.stop()
            self.status_label.config(
                text=f"❌ Erro: {str(e)}",
                fg="#f44336"
            )
            messagebox.showerror("Erro", f"Ocorreu um erro ao organizar a pasta:\n{str(e)}")
        
        finally:
            self.botao_escolher.config(state="normal")

def main():
    root = tk.Tk()
    app = OrganizadorPasta(root)
    root.mainloop()

if __name__ == "__main__":
    main()
