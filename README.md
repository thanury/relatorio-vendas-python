# 📊 Automação de Relatório de Vendas

Projeto desenvolvido em Python para automatizar a geração de relatórios de vendas a partir de um arquivo Excel.  

O sistema realiza o processamento dos dados utilizando Pandas e envia automaticamente um relatório formatado em HTML por e-mail.

---

## 🚀 Funcionalidades

- Leitura de dados a partir de arquivo Excel (`.xlsx`)
- Cálculo de faturamento por loja
- Cálculo de quantidade de produtos vendidos por loja
- Cálculo de ticket médio por loja
- Formatação monetária dos valores
- Geração de relatório em HTML
- Envio automático de e-mail via SMTP (Gmail)
- Uso de variável de ambiente para segurança da senha

---

## 🛠 Tecnologias Utilizadas

- Python 3
- Pandas
- OpenPyXL
- SMTP (Gmail)
- HTML para formatação do relatório
- Variáveis de ambiente (segurança)

---

## 📂 Estrutura do Projeto
automacao-relatorio-vendas/
│
├── main.py
├── vendas.xlsx
└── README.md

---

## ⚙️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://gitlab.com/seu-usuario/automacao-relatorio-vendas.git