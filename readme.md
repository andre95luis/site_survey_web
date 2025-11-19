# **Site Survey Wi-Fi – Ferramenta Web Completa**

Ferramenta para execução de **Site Survey Wi-Fi**, desenvolvida em **Python (FastAPI)** no backend e **HTML/CSS/JS puro** no frontend.
Permite realizar medições reais da intensidade de sinal Wi-Fi usando a **placa de rede do computador**, mapear paredes/obstáculos, gerar **mapas de calor** e exportar os dados para relatórios profissionais.

-

## **Funcionalidades**

###  **1. Upload da Planta do Local**

* Aceita imagens PNG/JPG.
* A planta é exibida como base para inserção de pontos e paredes.

### **2. Desenho de Paredes e Obstáculos**

O sistema suporta diferentes materiais, cada um com atenuação específica:

| Material      | Atenuação (dB) |
| ------------- | -------------- |
| Drywall       | 5 dB           |
| Concreto      | 15 dB          |
| Vidro simples | 4 dB           |
| Vidro duplo   | 8 dB           |

Paredes podem ser:

* Criadas com dois cliques (início → fim)
* Desfeitas individualmente
* Limpa todas de uma vez

###  **3. Coleta Real de Sinal Wi-Fi**

Cada clique na planta registra:

* SSID
* BSSID
* RSSI em dBm
* Intensidade em %
* Canal
* Frequência
* Coordenadas no mapa

A leitura é feita **no exato ponto físico onde o usuário está**, usando a placa de Wi-Fi do sistema operacional.

### 🌡️ **4. Geração Automática de Mapa de Calor**

* Interpolação INVERSE DISTANCE WEIGHTING (IDW)
* Consideração do efeito das paredes
* Heatmap colorido sobreposto à planta

###  **5. Exportação de Dados**

* Exporta todas as medições para CSV para uso em relatórios técnicos.

---

##  **Tecnologias Utilizadas**

| Camada      | Tecnologia                                                |
| ----------- | --------------------------------------------------------- |
| Backend     | Python 3, FastAPI, Uvicorn, Pillow                        |
| Frontend    | HTML5, Canvas API, CSS3, Vanilla JS                       |
| Sistema     | Leitura de sinal via `nmcli` (Linux) ou `netsh` (Windows) |
| Arquitetura | Web local (não depende de servidor externo)               |

---

#  **Instalação**

### **1. Clonar o repositório**

```bash
git clone https://github.com/seuusuario/seurepo.git
cd seurepo
```

### **2. Instalar dependências**

Usando o Makefile fornecido:

```bash
make install
```

---

# ▶ **Execução**

Para iniciar o backend e servir o frontend:

```bash
make run
```

Em seguida, abra no navegador:

```
http://localhost:8000
```

---

#  **Como Usar (Fluxo Completo do Survey)**

## 1. Carregar a planta

* Clique em **Carregar planta**
* Selecione a imagem desejada

## 2. Inserir paredes

* Selecione **Modo paredes**
* Escolha o material
* Clique na planta para criar paredes

## 3. Realizar as medições (Survey)

Este é o passo mais importante:

> **Vá até o ponto físico no ambiente e clique no ponto correspondente na planta.**

O sistema lerá automaticamente o sinal Wi-Fi através da sua placa de rede.

## 4. Gerar o mapa de calor

* Clique em **Gerar mapa de calor**
* O heatmap aparecerá sobre a planta

## 5. Exportar dados

* Use o botão **Exportar CSV** para baixar os dados e gerar relatórios.

---

#  Estrutura do Projeto

```
site-survey/
│
├── backend/
│   ├── main.py
│   ├── wifi_scanner.py
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── Makefile
└── README.md
```

---

# 🧪 Testando o Scanner Wi-Fi Manualmente (Linux)

Para validar a coleta no seu terminal:

```bash
nmcli -t -f SSID,BSSID,SIGNAL,CHAN,FREQ device wifi list
```

---

# Roadmap (Evolução)

* [ ] Geração automática de PDF com relatório profissional
* [ ] Suporte a múltiplos projetos salvos
* [ ] Ferramenta para desenho de portas e janelas
* [ ] Calibração automática de materiais
* [ ] Captura contínua ao andar com notebook

---

# 📄 Licença

MIT License — uso livre para estudos, projetos e aplicações comerciais.

---

#  Autoria

Este projeto foi construído com foco profissional para uso real em operações de **análise de cobertura Wi-Fi**, servindo também como **material de portfólio**.
