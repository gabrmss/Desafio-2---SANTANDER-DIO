#RESTAURA OS ARQUIVOS CRIPTOGRAFADOS

import os 
from pathlib import Path

LAB_DIR = Path("./sim_lab")

def restaurar_arquivos():
    count = 0
    for root, _, files in os.walk(LAB_DIR):
        for fname in files:
            p = Path(root) / fname
            if p.suffix == ".bak":
                original = p.with_suffix("")
                p.replace(original)
                count += 1
    print(f"Restauração concluída com sucesso.")
    print(f"Arquivos restaurados: {count}")

if __name__ == "__main__":
    restaurar_arquivos()
