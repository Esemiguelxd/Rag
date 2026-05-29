import tkinter as tk
from tkinter import scrolledtext
from pathlib import Path

from main import ask_question


# =========================
# FUNCIÓN PARA OBTENER PDFs
# =========================

def get_documents():

    documents_path = Path("documents")

    if not documents_path.exists():
        return ["No se encontró la carpeta documents"]

    pdfs = [file.name for file in documents_path.glob("*.pdf")]

    if not pdfs:
        return ["No hay archivos PDF cargados"]

    return pdfs


# =========================
# FUNCIÓN DEL BOTÓN
# =========================

def send_question():

    question = question_entry.get()

    if not question.strip():
        return

    # Mostrar mensaje usuario
    chat_area.insert(
        tk.END,
        f"\nTú\n{question}\n\n",
        "user"
    )

    # Limpiar input
    question_entry.delete(0, tk.END)

    # Mostrar loading
    chat_area.insert(
        tk.END,
        "Consultando respuesta...\n\n",
        "loading"
    )

    chat_area.yview(tk.END)
    window.update()

    # Obtener respuesta del modelo
    response = ask_question(question)

    # Eliminar loading
    chat_area.delete("end-3l", "end-1l")

    # Mostrar respuesta
    chat_area.insert(
        tk.END,
        f"🤖 Asistente IA\n{response}\n\n",
        "bot"
    )

    # Auto scroll
    chat_area.yview(tk.END)


# =========================
# VENTANA PRINCIPAL
# =========================

window = tk.Tk()

window.title("RAG AI Assistant")
window.geometry("1250x750")
window.configure(bg="#0b0f19")


# =========================
# SIDEBAR
# =========================

sidebar = tk.Frame(
    window,
    bg="#111827",
    width=280
)

sidebar.pack(
    side=tk.LEFT,
    fill=tk.Y
)

sidebar.pack_propagate(False)


# =========================
# LOGO / TÍTULO
# =========================

logo = tk.Label(
    sidebar,
    text="RAG AI",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#111827"
)

logo.pack(pady=(25, 5))


subtitle = tk.Label(
    sidebar,
    text="Asistente Inteligente\ncon Llama 3",
    font=("Arial", 11),
    fg="#9ca3af",
    bg="#111827",
    justify="center"
)

subtitle.pack(pady=(0, 25))


# =========================
# SECCIÓN DOCUMENTOS
# =========================

docs_title = tk.Label(
    sidebar,
    text="📄 Documentos cargados",
    font=("Arial", 12, "bold"),
    fg="white",
    bg="#111827"
)

docs_title.pack(anchor="w", padx=20)


docs_frame = tk.Frame(
    sidebar,
    bg="#1f2937"
)

docs_frame.pack(
    fill=tk.X,
    padx=15,
    pady=10
)


documents = get_documents()

for doc in documents:

    doc_label = tk.Label(
        docs_frame,
        text=f"• {doc}",
        font=("Arial", 10),
        fg="#d1d5db",
        bg="#1f2937",
        anchor="w",
        justify="left",
        wraplength=220
    )

    doc_label.pack(
        fill=tk.X,
        padx=10,
        pady=6
    )


# =========================
# MAIN CONTENT
# =========================

main_frame = tk.Frame(
    window,
    bg="#0b0f19"
)

main_frame.pack(
    side=tk.RIGHT,
    fill=tk.BOTH,
    expand=True
)


# =========================
# HEADER
# =========================

header = tk.Frame(
    main_frame,
    bg="#0b0f19",
    height=80
)

header.pack(fill=tk.X)

header.pack_propagate(False)


header_title = tk.Label(
    header,
    text="Chat con Documentos PDF",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#0b0f19"
)

header_title.pack(
    anchor="w",
    padx=30,
    pady=(18, 0)
)


header_subtitle = tk.Label(
    header,
    text="Haz preguntas y obtén respuestas basadas en tus documentos",
    font=("Arial", 11),
    fg="#94a3b8",
    bg="#0b0f19"
)

header_subtitle.pack(
    anchor="w",
    padx=30
)


# =========================
# CHAT AREA
# =========================

chat_frame = tk.Frame(
    main_frame,
    bg="#0b0f19"
)

chat_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=20,
    pady=10
)


chat_area = scrolledtext.ScrolledText(
    chat_frame,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#111827",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=20,
    pady=20
)

chat_area.pack(
    fill=tk.BOTH,
    expand=True
)


# =========================
# ESTILOS MENSAJES
# =========================

chat_area.tag_config(
    "user",
    foreground="#60a5fa",
    font=("Arial", 12, "bold")
)

chat_area.tag_config(
    "bot",
    foreground="#34d399"
)

chat_area.tag_config(
    "loading",
    foreground="#facc15"
)


# =========================
# INPUT AREA
# =========================

bottom_frame = tk.Frame(
    main_frame,
    bg="#0b0f19",
    height=100
)

bottom_frame.pack(
    fill=tk.X,
    padx=20,
    pady=15
)


input_container = tk.Frame(
    bottom_frame,
    bg="#111827",
    bd=0
)

input_container.pack(
    fill=tk.X
)


# =========================
# INPUT
# =========================

question_entry = tk.Entry(
    input_container,
    font=("Arial", 13),
    bg="#111827",
    fg="white",
    insertbackground="white",
    relief="flat"
)

question_entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=20,
    pady=18,
    ipady=8
)


# =========================
# BOTÓN ENVIAR
# =========================

send_button = tk.Button(
    input_container,
    text="Enviar",
    command=send_question,
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2"
)

send_button.pack(
    side=tk.RIGHT,
    padx=15,
    pady=12
)


# =========================
# MENSAJE INICIAL
# =========================

chat_area.insert(
    tk.END,
    "🤖 Bienvenido al Sistema RAG Inteligente\n\n"
    "Puedes hacer preguntas sobre los documentos PDF cargados en el sistema.\n\n"
    "El modelo utilizará únicamente la información encontrada dentro de los documentos.\n\n",
    "bot"
)


# =========================
# ENTER PARA ENVIAR
# =========================

window.bind(
    "<Return>",
    lambda event: send_question()
)


# =========================
# EJECUTAR APP
# =========================

window.mainloop()