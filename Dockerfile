# Pega um Linux minúsculo que já vem com Python instalado
FROM python:3.9-alpine

# Cria uma pasta chamada /app dentro da caixa e entra nela
WORKDIR /app

# Copia todos os nossos arquivos do VS Code para dentro da caixa
COPY . .

# Lê a lista de compras e instala o que precisa
RUN pip install -r requirements.txt

# Diz qual comando a caixa deve rodar quando for ligada
CMD ["python", "app.py"]