import os
from pathlib import Path
from datetime import datetime

LAB_DIR = Path("./sim_lab")
if not LAB_DIR.exists():
    raise SystemExit("Diretório ./sim_lab não encontrado. Rode create_test_files.py primeiro.")

def ransomware():
    for root, _, files in os.walk(LAB_DIR):
        for fname in files:
            path = Path(root) / fname
            if path.suffix.lower() == ".txt":
                #BACKUP ORIGINAL
                bak = path.with_suffix(path.suffix + ".bak")
                path.replace(bak)
                
                
                with open(path, "w", encoding="utf-8") as f:
                    f.write("===FILE ENCRYPTED===")
                    f.write("Todos os seus arquivos foram criptografados.\n")
                    f.write("Para descriptografar siga todas as instruções.\n")
                    f.write("Não mude ou edite esse arquivo.\n")

        ransom_note = LAB_DIR / "RANSOM_NOTE.txt"
        ransom_note.write_text(
            "Seus arquivos foram criptografados <3.\n"
            "Para recuperar envie 2 BTC para X"
            "Envie o ID de transação para teste123@proton.me\n"
            "Até a data: 03/11/2025"
            "Instruções:\n"
            "1) Após o pagamento, envie o ID para o email acima.\n"
            "2) Receberá um utilitário de descriptografia e instruções.\n"
            "3) Não tente restaurar arquivos por conta própria — isso pode corromper dados.\n\n"
        )
        print("Simulação concluída. Nota de resgate criada.")


if __name__ == "__main__":
    ransomware()            
