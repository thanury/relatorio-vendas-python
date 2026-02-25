# importar a base de dados
import pandas as pd
import smtplib
import os
from email.message import EmailMessage

# visualizar a base de dados
tabela_vendas = pd.read_excel('vendas.xlsx')
pd.set_option('display.max_columns', None)  # para mostrar todas as colunas
print(tabela_vendas)

# faturamento por loja
faturamento_loja = tabela_vendas[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento_loja)

# quantidade de produtos vendidos por loja
quantidade_produtos = tabela_vendas[['ID Loja', 'Quantidade']].groupby('ID Loja').sum()
print(quantidade_produtos)

# ticket médio por produto em cada loja
print('-' * 50)
ticket_medio = (faturamento_loja['Valor Final'] / quantidade_produtos['Quantidade']).to_frame(name='Ticket Médio')
print(ticket_medio)

# Copiar DataFrames para não alterar os originais
faturamento_email = faturamento_loja.copy()
ticket_email = ticket_medio.copy()

# Formatar como moeda
faturamento_email['Valor Final'] = faturamento_email['Valor Final'].map(lambda x: f"R$ {x:,.2f}")
ticket_email['Ticket Médio'] = ticket_email['Ticket Médio'].map(lambda x: f"R$ {x:,.2f}")

# Gerar HTML simples
faturamento_loja_formatado = faturamento_email.to_html(border=0)
quantidade_html = quantidade_produtos.to_html(border=0)
ticket_medio_formatado = ticket_email.to_html(border=0)

# Criar HTML do email
mensagem_html = f"""
<html>
<body>
<h2>Relatório de Vendas</h2>

<h3>Faturamento por Loja</h3>
{faturamento_loja_formatado}

<h3>Quantidade de Produtos Vendidos</h3>
{quantidade_html}

<h3>Ticket Médio por Loja</h3>
{ticket_medio_formatado}

<br>
<p>Atenciosamente,<br>
Thanury Tanisue</p>

</body>
</html>
"""

# Dados de envio
remetente = 'thanurytanisue@gmail.com'
destinatario = 'meh.lucas@gmail.com'
assunto = 'Relatório de Vendas'
senha = os.getenv("EMAIL_SENHA")
if senha is None:
    raise ValueError("Senha não encontrada na variável de ambiente")

# Criar mensagem
mensagem = EmailMessage()
mensagem['From'] = remetente
mensagem['To'] = destinatario
mensagem['Subject'] = assunto
mensagem.set_content("Seu cliente de email não suporta HTML.")
mensagem.add_alternative(mensagem_html, subtype="html")

# Realizar o envio do email
try:
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(remetente, senha)
        smtp.send_message(mensagem)
    print("Email enviado com sucesso!")
except Exception as e:
    print("Erro ao enviar email:", e)