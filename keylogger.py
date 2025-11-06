#Simula atividade de um keylogger gerando logs fictícios de digitação.

import random
import time
from pathlib import Path

LOG_PATH = Path("./sim_lab/keystrokes_log.txt")

frases_exemplo = [
    "login: usuario@exemplo.com",
    "senha: 123456",
    "comando: sudo apt update",
    "mensagem: Projeto enviado com sucesso!"
    "busca: como simular ransomware em python."
]

def simular_digitação():
    with LOG_PATH.open("w", encoding="utf-8") as log:
        for _ in range(10):
            frase = random.choice(frases_exemplo)
            for c in frase:
                log.write(c)
                log.flush()
                time.sleep(0.02)
            log.write("\n")
print(f"Log gerado em: {LOG_PATH.resolve()}")

if __name__ == "__main__":
    simular_digitação
