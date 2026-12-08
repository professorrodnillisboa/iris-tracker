# 👁️ Iris Tracker: interface homem-máquina com o olhar

Interface homem-máquina que usa visão computacional para controlar hardware externo através do olhar. Com a biblioteca MediaPipe (Face Mesh com íris), o sistema rastreia em tempo real a posição da íris por uma webcam comum, sem sensores infravermelhos caros.

O script em Python processa os marcos faciais para isolar o movimento ocular. Ao detectar uma direção (cima, baixo, esquerda ou direita), envia um comando pela porta serial para um Arduino, que aciona os componentes físicos.

Além de visão computacional e da normalização das coordenadas dos olhos, o projeto abre a discussão sobre tecnologias assistivas: os alunos podem adaptar o sistema para controlar cadeiras de rodas motorizadas, próteses ou interfaces de computador apenas com o olhar.

## 📋 Ficha do projeto

| | |
|---|---|
| Linguagem | Python 3 |
| IA | Google MediaPipe |
| Hardware | Arduino Uno / Nano |
| Função | Rastreamento ocular |
| Comunicação | Serial (UART) |

## 💻 Código

- [`iris_tracker.py`](iris_tracker.py)
- [`controle_leds.ino`](controle_leds.ino)

Trechos com a lógica principal do rastreamento (Python) e do acionamento (Arduino). A função `send_cmd`, a abertura da porta serial e as definições dos pinos ficam a cargo de cada montagem.

Código publicado originalmente no portal [Ciência Makers](https://cienciamakers.com.br/projeto-iris-tracker).

## 👤 Autor

Prof. Rodnil Lisbôa · [professorrodnil.com.br](https://professorrodnil.com.br) · [Ciência Makers](https://cienciamakers.com.br)
