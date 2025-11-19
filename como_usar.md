📌 1. Carregar a planta do local

Abra o navegador em:

http://localhost:8000


Clique em Carregar planta.

Escolha a imagem da planta (JPG/PNG).

A imagem aparecerá no painel principal.

🧱 2. Desenhar paredes e obstáculos (opcional, mas recomendado)

Para que o mapa de calor seja mais realista, você pode informar a posição de:

Paredes de drywall

Paredes de concreto

Vidro simples

Vidro duplo

Como fazer:

Clique em Modo paredes.

Selecione o material da parede.

Na planta:

Clique uma vez para marcar o início da parede.

Clique novamente para marcar o fim.

Repita isso para todas as paredes/obstáculos relevantes.

Use:

Desfazer parede → remove a última criada.

Limpar paredes → remove todas.

📡 3. Realizar o Site Survey (coleta de sinal)

👉 Este é o passo mais importante do processo.

O sistema não faz o scan automaticamente do ambiente:
ele mede o Wi-Fi exatamente onde você está fisicamente no momento em que você clica na planta.

Ou seja:

Você se posiciona no ambiente (por exemplo: sala de reunião A).

Olha para a planta no navegador.

Clica na planta no ponto equivalente ao local onde você está.

O sistema executa a leitura da placa Wi-Fi do notebook e salva:

SSID

BSSID

dBm (força do sinal)

Canal

Freq.

Posição X/Y no mapa

Para medir:

Clique em Modo medição.

(Opcional) Digite o SSID a medir — se deixar vazio, ele pega a melhor rede visível.

Vá fisicamente até o ponto do local.

Clique na planta na posição correspondente.

O ponto ficará marcado em vermelho e aparecerá na lista lateral.

Repita isso para todas as áreas do ambiente físico.

🎨 4. Gerar o mapa de calor

Quando você já tiver vários pontos medidos:

Clique em Gerar mapa de calor.

O sistema irá:

Usar os dBm medidos

Considerar distância entre pontos

Aplicar atenuação das paredes inseridas

Criar uma imagem colorida sobre a planta

O resultado aparece imediatamente sobre a planta.

As cores representam:

🔴 Vermelho → sinal muito forte

🟡 Amarelo → forte

🟢 Verde → médio

🔵 Azul → fraco

🧾 5. Exportar os dados

Se quiser salvar ou analisar os pontos coletados:

Clique em Exportar CSV

O arquivo conterá:

timestamp

SSID

BSSID

dBm

Canal

Frequência

Coordenadas (x,y) no mapa

Ideal para criar relatórios.