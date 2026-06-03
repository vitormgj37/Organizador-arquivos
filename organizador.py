import os
import shutil

# ================================
# CONFIGURAÇÃO
# ================================

# Coloque o caminho da pasta que quer organizar
# Exemplo: "C:/Users/vitor/Downloads"
pasta_alvo = "C:/Users/vitor/Downloads/teste"

# Tipos de arquivo e suas pastas destino
tipos = {
    "Imagens":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".pptx"],
    "Videos":     [".mp4", ".avi", ".mov", ".mkv", ".wmv"],
    "Audio":      [".mp3", ".wav", ".aac", ".flac"],
    "Compactados":[".zip", ".rar", ".7z", ".tar", ".gz"],
    "Codigo":     [".py", ".js", ".html", ".css", ".json", ".csv"],
    "Outros":     []
}

# ================================
# ORGANIZAÇÃO
# ================================

def organizar_pasta(pasta):
    arquivos = os.listdir(pasta)
    
    organizados = 0
    
    for arquivo in arquivos:
        caminho_arquivo = os.path.join(pasta, arquivo)
        
        # Pula pastas, só move arquivos
        if os.path.isdir(caminho_arquivo):
            continue
        
        # Pega a extensão do arquivo
        _, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()
        
        # Descobre qual pasta destino
        pasta_destino = "Outros"
        for categoria, extensoes in tipos.items():
            if extensao in extensoes:
                pasta_destino = categoria
                break
        
        # Cria a pasta destino se não existir
        caminho_destino = os.path.join(pasta, pasta_destino)
        os.makedirs(caminho_destino, exist_ok=True)
        
        # Move o arquivo
        destino_final = os.path.join(caminho_destino, arquivo)
        shutil.move(caminho_arquivo, destino_final)
        
        print(f"✅ {arquivo} → {pasta_destino}/")
        organizados += 1
    
    print(f"\n🎉 {organizados} arquivos organizados com sucesso!")

# ================================
# EXECUTAR
# ================================
print(f"📂 Organizando pasta: {pasta_alvo}\n")
organizar_pasta(pasta_alvo)