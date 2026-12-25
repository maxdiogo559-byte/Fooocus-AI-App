import os
import subprocess
import sys
from pathlib import Path

import gradio as gr

ROOT = Path(__file__).resolve().parent
FOOOCUS_DIR = Path(os.getenv("FOOOCUS_DIR", ROOT / "Fooocus"))
PORT = int(os.getenv("PORT", "7860"))

def launch_backend():
    entry = FOOOCUS_DIR / "entry_with_update.py"
    if not entry.exists():
        return "Backend Fooocus não encontrado. Configure FOOOCUS_DIR ou clone o projeto oficial em ./Fooocus."
    try:
        proc = subprocess.Popen(
            [sys.executable, str(entry), "--listen", "127.0.0.1", "--port", "7865"],
            cwd=str(FOOOCUS_DIR),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.STDOUT,
        )
        return f"Backend iniciado (PID {proc.pid}). Abra a interface do Fooocus na porta 7865."
    except Exception as exc:
        return f"Falha ao iniciar o backend: {exc}"

with gr.Blocks(title="Fooocus AI Studio", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Fooocus AI Studio\n### Geração e edição de imagens com IA")
    gr.Markdown("Esta é a camada inicial de interface. Para gerar imagens, é necessário instalar o motor Fooocus e configurar uma máquina com GPU.")
    status = gr.Textbox(label="Estado do backend", value="Aguardando inicialização", interactive=False)
    start = gr.Button("Iniciar Fooocus", variant="primary")
    start.click(launch_backend, outputs=status)
    gr.Markdown("[Projeto Fooocus oficial](https://github.com/lllyasviel/Fooocus)")

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=PORT)
