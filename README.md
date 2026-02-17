# Gmail Promo Cleaner

Automação em Python que remove e-mails da aba **Promoções** do Gmail usando a **API oficial do Google**.

## 🚀 Funcionalidades
- Autenticação OAuth 2.0
- Listagem de e-mails da categoria PROMOTIONS
- Exclusão em lote
- Uso seguro (tokens não versionados)

## 🛠 Tecnologias
- Python 3
- Google Gmail API
- OAuth 2.0

## 🔐 Segurança
Arquivos sensíveis (`credentials.json` e `token.json`) **não são versionados**.
Cada usuário deve criar suas próprias credenciais no Google Cloud.

## ▶️ Como usar
1. Clone o repositório
2. Crie suas credenciais no Google Cloud
3. Execute:
```bash
pip install -r requirements.txt
python apagar.py
