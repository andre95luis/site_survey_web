# Makefile para o sistema de Site Survey Wi-Fi

# Comando python (ajuste se na sua máquina for "python3")
PYTHON ?= python

# Pasta onde está o backend (main.py)
BACKEND_DIR := backend

# Target padrão (se rodar só "make")
.DEFAULT_GOAL := help

.PHONY: help install run clean

help:
	@echo ""
	@echo "Comandos disponíveis:"
	@echo "  make install   - Instala as dependências Python (FastAPI, Uvicorn, Pillow)"
	@echo "  make run       - Sobe o servidor backend e serve o frontend em http://localhost:8000"
	@echo "  make clean     - (Opcional) Remove arquivos temporários do Python"
	@echo ""

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install fastapi uvicorn Pillow

run:
	cd $(BACKEND_DIR) && $(PYTHON) -m uvicorn main:app --reload

clean:
	@echo "Limpando arquivos temporários..."
	@find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
	@find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "Pronto."
