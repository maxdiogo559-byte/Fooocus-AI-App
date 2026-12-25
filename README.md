# Fooocus AI App

Interface web para executar o Fooocus em um ambiente com GPU.

## Importante
Este repositório contém a camada de aplicação e configuração de execução. O motor Fooocus e os modelos SDXL são obtidos do projeto upstream durante a preparação do ambiente; não são armazenados neste repositório. A geração exige GPU compatível e bastante memória. GitHub Pages não executa modelos de IA.

## Executar
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

A aplicação usa Gradio para apresentar a interface e encaminha a geração para o backend Fooocus quando este estiver instalado/configurado.

## Projeto upstream
- https://github.com/lllyasviel/Fooocus
- Licença upstream: GPL-3.0. Consulte também LICENSE.

## Deploy
Use uma máquina/serviço com GPU NVIDIA. Um serviço gratuito sem GPU pode não conseguir gerar imagens.
