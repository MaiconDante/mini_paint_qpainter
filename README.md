# 🎨 Mini Paint QPainter

Um mini editor gráfico sendo um paint simpes, desenvolvido com **Python + PySide6 + QPainter**, criado com foco em aprendizado prático de interfaces gráficas, desenho 2D e arquitetura de aplicações desktop.

---

## ✨ Funcionalidades

- 🖌️ Desenho livre com mouse (canvas interativo)
- ✏️ Ferramenta lápis
- 🧽 Ferramenta borracha
- 🎚️ Controle de espessura do lápis
- 🎨 Seleção de cor do lápis
- 🖼️ Troca de cor de fundo do canvas
- ↩️ Desfazer (Undo)
- 🧹 Limpar tela
- 💾 Exportação para PNG
- ✨ Renderização com Anti-Aliasing (suavização)

---

## 🧠 Conceitos aplicados

Este projeto foi desenvolvido com foco em aprendizado prático de:

- PySide6 (Qt for Python)
- QPainter (renderização 2D)
- Eventos de mouse (press, move, release)
- Sistema de strokes (desenho por segmentos)
- Arquitetura modular (MainWindow, Tools, Canvas)
- ToolManager (gerenciamento de ferramentas)
- Separação de responsabilidades (MVC simplificado)
- Boas práticas de UI desktop

---

## 🏗️ Arquitetura do projeto

```
MainWindow
│
├── ToolManager
│   ├── PenTool
│   └── EraserTool
│
└── PaintArea (Canvas)
    └── Renderização com QPainter
```

---

## 📂 Estrutura de pastas

```
mini_paint_qpainter/
│
├── main.py
│
├── ui/
│   └── main_window.py
│
├── widgets/
│   └── paint_area.py
│
├── tools/
│   ├── tool_manager.py
│   ├── pen_tool.py
│   └── eraser_tool.py
│
├── assets/
│   └── icon.png
│
└── README.md
```

---

## ⚙️ Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/MaiconDante/mini_paint_qpainter.git
cd mini_paint_qpainter
```

### 2. Crie ambiente virtual (opcional)
```bash
python -m venv venv
```

Ativar:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instale dependências
```bash
pip install PySide6
```

### 4. Execute o projeto
```bash
python main.py
```

---

## 🖼️ Interface

- Toolbar superior com ferramentas
- Slider de espessura
- Canvas central de desenho
- Feedback visual de ferramenta ativa

---

## 🎯 Objetivo do projeto

Este projeto foi criado com foco em aprendizado de:

- Desenvolvimento de interfaces gráficas com Qt
- Renderização manual com QPainter
- Arquitetura modular em Python
- Construção incremental de software
- Boas práticas com Git e commits semânticos

---

## 📌 Melhorias futuras

- 🧱 Sistema de layers (camadas)
- 🔷 Ferramentas de formas (linha, círculo, retângulo)
- 🔍 Zoom e pan no canvas
- ✂️ Seleção de área
- 💾 Exportação SVG
- ⏱️ Histórico de versões do desenho

---

## 👨‍💻 Autor

**Maicon Dante**
Projeto desenvolvido como estudo prático de Python + Qt.

---

## ⭐ Se gostou

Se este projeto te ajudou no aprendizado, deixe uma estrela no repositório ⭐