# API Pet Shop (Loja) — Grupo 09

## Integrantes
- Kayro Rafael Freitas Brasil (Líder / Integrador)
- Eneias Henrique Silva dos Santos (Modelagem)
- Rhouseanne Cristine Sousa Soares (API)
- Tereza Raquel Garrido de Jesus Pinheiro (Documentação)

## Sobre o Projeto
Esta API REST foi construída em Django e Django REST Framework para controlar o estoque de produtos de um pet shop. Ela permite cadastrar, listar, filtrar, atualizar e remover produtos de categorias como ração, brinquedos, higiene e acessórios. Também oferece uma rota de venda com baixa automática de estoque e bloqueio quando não há saldo suficiente.

## Como instalar e rodar

```bash
git clone [https://github.com/SEU-USUARIO/petshop-api.git](https://github.com/SEU-USUARIO/petshop-api.git)
cd petshop-api

python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux/Mac:
# source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver