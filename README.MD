SmartBreak – IoT para Bem-Estar no Trabalho

Global Solution FIAP 2025 – O Futuro do Trabalho

👤 Integrantes

Felipe Bernardes – RM 564360

Guilherme Romero – RM 564431

Video Projeto : https://youtu.be/dmLZa-GixR8

📌 Descrição do Projeto

O SmartBreak é uma solução IoT desenvolvida com ESP32 + sensores ambientais que monitora o bem-estar do trabalhador em tempo real, enviando dados para um dashboard criado no Node-RED via MQTT.

O sistema identifica situações que podem aumentar o estresse — como calor, baixa umidade e iluminação insuficiente — e recomenda pausas automáticas.

🎯 Objetivos

Promover melhor saúde ocupacional

Reduzir estresse e fadiga

Melhorar produtividade

Aplicar IoT + MQTT + automação inteligente

Conectar hardware ao Node-RED em um sistema real-time

🧩 Arquitetura da Solução
Eletrônica (Wokwi)

ESP32

DHT22 (temperatura + umidade)

LDR (iluminação)

LED de alerta

Buzzer

Botão de pausa

Comunicação

Protocolo MQTT

Broker: broker.hivemq.com ou Mosquitto local

Tópicos usados:

smartbreak/device1/telemetry (publicação do ESP32 → Node-RED)

smartbreak/device1/command (retorno do Node-RED → ESP32)

Software

ESP32 (Arduino)

Node-RED Dashboard

Wokwi Simulator

🛰 Como funciona

O ESP32 lê temperatura, umidade, luz e stress.

Publica dados no tópico MQTT telemetry.

Node-RED exibe em gauges, gráficos e lógica.

Se stress alto, Node-RED publica ALERT_ON.

ESP32 aciona LED/buzzer e exibe no Serial Monitor.

🚀 Instalação e Execução
1. Clone o repositório
git clone https://github.com/SEU_REPO/smartbreak.git

2. Instale dependências do ESP32

No Arduino IDE → Sketch → Include Library → Manage Libraries:

PubSubClient

DHT Sensor Library

dhtESP32-rmt

3. Rode o Wokwi

Link da simulação:
👉 https://wokwi.com/projects/447887729868018689

4. Importar Flow no Node-RED

Copie o arquivo smarbreak-flow.json

Node-RED → Menu → Import → Cole → Deploy

Abra o dashboard em:

http://localhost:1880/ui

📡 Explicação MQTT (requerido na entrega)

O ESP32 se conecta ao broker MQTT broker.hivemq.com:1883

Publica dados em JSON:

{
  "temperature": 24.5,
  "humidity": 50.2,
  "light": 60,
  "stressIndex": 42,
  "needBreak": false
}


Node-RED recebe, processa e exibe no dashboard

Node-RED publica comandos como "ALERT_ON"
