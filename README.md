# 🚪 Porta Automática com Senha - ESP32

Este repositório contém o código do projeto **Porta Automática com Senha**, desenvolvido durante a disciplina de **IoT** no curso técnico de **Desenvolvimento de Sistemas**.  
O objetivo foi criar um sistema de segurança interativo que abre uma porta utilizando **ESP32, servomotor, OLED, botões e LEDs**, validando o acesso através de uma senha numérica.

---

## 📌 Índice
- [Descrição](#descrição)
- [Objetivos do Projeto](#objetivos-do-projeto)
- [Tecnologias e Componentes](#tecnologias-e-componentes)
- [Montagem do Circuito](#montagem-do-circuito)
- [Como Executar](#como-executar)
- [Autores](#autores)
- [Agradecimentos](#agradecimentos)

---

## Descrição
O projeto consiste em uma **porta automática controlada por senha**:  
- O usuário possui **4 botões**, onde cada botão representa um dígito da senha.  
- Por exemplo, se a senha for `1234`, o usuário deve dar **1 clique no primeiro botão, 2 no segundo, 3 no terceiro e 4 no quarto**.  
- A senha digitada é exibida no **OLED 0.96**.  
- Após pressionar o botão **Enter**, o sistema valida a senha:  
  - **Senha correta:** o **servo motor é acionado**, abrindo a porta, o **LED verde acende** e uma mensagem de sucesso aparece no OLED.  
  - **Senha incorreta:** o **servo não é acionado**, o **LED vermelho acende** e uma mensagem de erro é exibida no OLED.  

---

## Objetivos do Projeto
- Praticar conceitos de **IoT e sistemas embarcados**.  
- Integrar **hardware e software**, incluindo LEDs, servomotor, OLED e botões.  
- Desenvolver lógica de programação para **validação de senha**.  
- Criar uma interface visual simples para **feedback do usuário**.  

---

## Tecnologias e Componentes
- ESP32  
- Protoboard  
- Servomotor  
- OLED 0.96  
- 4 Push buttons para digitar a senha  
- 1 Push button para Enter  
- LED verde e LED vermelho  

---

## Montagem do Circuito
- Conecte os **4 botões de dígito** e o botão **Enter** aos pinos configurados no código.  
- Conecte o **LED verde** e **LED vermelho** aos pinos configurados.  
- Conecte o **servomotor** ao pino PWM definido no código.  
- Conecte o **OLED** via I2C ao ESP32.  
*(Adicione foto ou diagrama se disponível.)*  

---

## Como Executar
1. Clone este repositório:  
   ```bash
    git clone https://github.com/SEU-USUARIO/porta-esp32.git
    ```

2. Abra o projeto na IDE compatível com MicroPython.

3. Conecte o ESP32 ao computador.

4. Faça o upload do código.

5. Monte o circuito conforme a seção Montagem do Circuito

6. Ligue o sistema e teste digitando a senha e pressionando Enter.


## Autores

- Gabriel Alves de Macedo
- Matheus Wincler Santos
- Richard de Oliveira Ribeiro


## Agradecimentos

Agradecemos aos professores João e Rafael pelo apoio e orientação durante o desenvolvimento do projeto.