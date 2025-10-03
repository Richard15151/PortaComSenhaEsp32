from machine import Pin, PWM, I2C
from time import sleep, sleep_ms
import ssd1306

# ---- OLED ----
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

def mostrar_texto(l1="", l2="", l3=""):
    oled.fill(0)
    oled.text(l1, 0, 0)
    oled.text(l2, 0, 20)
    oled.text(l3, 0, 40)
    oled.show()

# ---- LEDs ----
led_verde = Pin(2, Pin.OUT)     # LED verde (acesso liberado)
led_vermelho = Pin(4, Pin.OUT) # LED vermelho (acesso negado)

# ---- Botões ----
botoes = [
    Pin(23, Pin.IN, Pin.PULL_UP),
    Pin(32, Pin.IN, Pin.PULL_UP),
    Pin(33, Pin.IN, Pin.PULL_UP),
    Pin(19, Pin.IN, Pin.PULL_UP)
]

# Botão ENTER separado
botao_enter = Pin(5, Pin.IN, Pin.PULL_UP)

# ---- Servo motor ----
servo = PWM(Pin(26), freq=50)

def set_angle(angle):
    duty = int(((angle / 180) * 7150) + 1638)
    servo.duty_u16(duty)
set_angle(0)

# ---- Senha configurada ----
senha_correta = [1, 2, 3, 4]  # exemplo → senha = 1234
entrada = [0, 0, 0, 0]        # valores atuais

# ---- Funções ----
def esperar_botao():
    while True:
        # Verifica botões de dígitos
        for i, botao in enumerate(botoes):
            if botao.value() == 0:
                while botao.value() == 0:
                    sleep_ms(10)
                return i
        # Verifica botão ENTER
        if botao_enter.value() == 0:
            while botao_enter.value() == 0:
                sleep_ms(10)
            return "ENTER"

def verificar_senha():
    global entrada
    if entrada == senha_correta:
        led_verde.value(1)
        mostrar_texto("Senha Correta!", "Porta abrindo...")
        set_angle(180)  # abre porta
        sleep(4)
        set_angle(0)    # fecha porta
        sleep(1)
        led_verde.value(0)
    else:
        led_vermelho.value(1)
        mostrar_texto("Senha Errada!", "Tente de novo")
        sleep(2)
        led_vermelho.value(0)
    entrada[:] = [0,0,0,0]  # zera valores

# ---- Programa principal ----
mostrar_texto("Porta Segura", "Digite a senha")

while True:
    botao_pressionado = esperar_botao()
   
    if botao_pressionado == "ENTER":
        verificar_senha()
        mostrar_texto("Digite a senha")
    else:
        # Incrementa a caixinha correspondente
        if entrada[botao_pressionado] < 9:
            entrada[botao_pressionado] += 1
       
        # Mostra no OLED os dígitos atuais
        mostrar_texto("Senha:", f"{entrada[0]}{entrada[1]}{entrada[2]}{entrada[3]}")