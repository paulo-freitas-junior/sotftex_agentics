# Imagem base
FROM python:3.12-slim

# Diretório de trabalho
WORKDIR /app

# Copia as dependências
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia a aplicação
COPY . .

# Porta utilizada
EXPOSE 5000

# Comando de inicialização
CMD ["python", "-u" "app.py"]