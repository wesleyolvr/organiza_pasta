# 📁 Organizador de Pastas

Um script Python simples e intuitivo para organizar arquivos automaticamente por tipo em uma pasta escolhida pelo usuário.

## 🎯 Sobre o Projeto

Este projeto demonstra a praticidade do Python para criar soluções rápidas e eficientes para tarefas do dia a dia. Com uma interface gráfica simples e amigável, você pode organizar todos os arquivos de uma pasta em subpastas categorizadas por tipo de arquivo.

## ✨ Funcionalidades

- **Interface Gráfica Intuitiva**: Botão simples para escolher a pasta desejada
- **Organização Automática**: Separa arquivos por tipo automaticamente
- **Múltiplas Categorias**: Organiza em PDFs, Imagens, Vídeos, Instaladores, Documentos, Músicas, Arquivos Compactados, Código e Outros
- **Não Recursivo**: Organiza apenas os arquivos da pasta selecionada, não mexe em subpastas
- **Prevenção de Sobrescrita**: Se já existir um arquivo com o mesmo nome, adiciona um número ao final

## 📋 Requisitos

- Python 3.6 ou superior
- Bibliotecas padrão do Python (tkinter já vem instalado com Python no Windows)

## 🚀 Como Usar

1. Execute o script:
   ```bash
   python organizador_pasta.py
   ```

2. Clique no botão "📂 Escolher Pasta para Organizar"

3. Selecione a pasta que deseja organizar

4. Aguarde a organização automática dos arquivos

5. Pronto! Seus arquivos estarão organizados em subpastas por tipo

## 📂 Categorias de Arquivos

O script organiza os arquivos nas seguintes categorias:

- **PDFs**: Arquivos `.pdf`
- **Imagens**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.ico`
- **Vídeos**: `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.webm`
- **Instaladores**: `.exe`, `.msi`, `.deb`, `.rpm`, `.dmg`, `.pkg`
- **Documentos**: `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.xls`, `.xlsx`, `.ppt`, `.pptx`
- **Músicas**: `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.m4a`
- **Arquivos Compactados**: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
- **Código**: `.py`, `.js`, `.html`, `.css`, `.java`, `.cpp`, `.c`, `.json`, `.xml`
- **Outros**: Qualquer outro tipo de arquivo não listado acima

## ⚠️ Observações Importantes

- O script organiza **apenas os arquivos diretamente na pasta selecionada**, não organiza arquivos dentro de subpastas
- As subpastas existentes não são modificadas
- Se já existir um arquivo com o mesmo nome na pasta de destino, o script adiciona um número ao final do nome para evitar sobrescrita
- Os arquivos são **movidos** (não copiados), então certifique-se de que realmente deseja organizar a pasta antes de executar

## 🛠️ Tecnologias Utilizadas

- **Python 3**: Linguagem de programação
- **tkinter**: Biblioteca padrão para interface gráfica
- **pathlib**: Para manipulação de caminhos de arquivos
- **shutil**: Para operações de movimentação de arquivos

## 📝 Exemplo de Uso

```
Pasta Original:
📁 MinhaPasta/
  📄 documento.pdf
  🖼️ foto.jpg
  🎬 video.mp4
  📄 texto.txt
  📦 arquivo.zip

Após Organização:
📁 MinhaPasta/
  📁 PDFs/
    📄 documento.pdf
  📁 Imagens/
    🖼️ foto.jpg
  📁 Vídeos/
    🎬 video.mp4
  📁 Documentos/
    📄 texto.txt
  📁 Arquivos Compactados/
    📦 arquivo.zip
```

## 💡 Por que Python?

Este projeto demonstra algumas das vantagens do Python:

- **Simplicidade**: Código limpo e fácil de entender
- **Bibliotecas Padrão**: Usa apenas bibliotecas que já vêm com Python
- **Rapidez de Desenvolvimento**: Interface gráfica criada rapidamente com tkinter
- **Praticidade**: Solução útil para um problema comum do dia a dia

## 📄 Licença

Este projeto é de código aberto e pode ser usado livremente.
