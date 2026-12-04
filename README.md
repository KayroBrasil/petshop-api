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
```

## Endpoints da API

| Verbo | Rota | Descrição | Status de sucesso |
|---|---|---|---|
| `GET` | `/api/produtos/` | Lista todos os produtos (aceita `?categoria=` e `?ativo=`) | `200 OK` |
| `POST` | `/api/produtos/` | Cadastra um novo produto | `201 Created` |
| `GET` | `/api/produtos/{id}/` | Detalha um produto pelo ID | `200 OK` |
| `PUT` | `/api/produtos/{id}/` | Substitui todos os campos de um produto | `200 OK` |
| `PATCH` | `/api/produtos/{id}/` | Atualiza parcialmente um produto | `200 OK` |
| `DELETE` | `/api/produtos/{id}/` | Remove um produto | `204 No Content` |
| `POST` | `/api/produtos/{id}/vender/` | Baixa o estoque do produto (`409` se insuficiente) | `200 OK` |
| `GET` | `/api/produtos/resumo/` | Mostra contagem total, ativos e inativos (`@api_view`) | `200 OK` |

## Exemplos de Requisição e Resposta

### `POST /api/produtos/` (201 Created)
**Requisição:**
```json
{
  "nome": "Racao Golden 15kg",
  "categoria": "racao",
  "preco": "179.90",
  "estoque": 10,
  "ativo": true
}
```
**Resposta:**
```json
{
  "id": 1,
  "nome": "Racao Golden 15kg",
  "categoria": "racao",
  "preco": "179.90",
  "estoque": 10,
  "ativo": true,
  "criado_em": "2026-12-03T22:30:00-03:00"
}
```

### `GET /api/produtos/` (200 OK)
**Resposta:**
```json
[
  {
    "id": 1,
    "nome": "Racao Golden 15kg",
    "categoria": "racao",
    "preco": "179.90",
    "estoque": 10,
    "ativo": true,
    "criado_em": "2026-12-03T22:30:00-03:00"
  }
]
```

### `GET /api/produtos/1/` (200 OK)
**Resposta:**
```json
{
  "id": 1,
  "nome": "Racao Golden 15kg",
  "categoria": "racao",
  "preco": "179.90",
  "estoque": 10,
  "ativo": true,
  "criado_em": "2026-12-03T22:30:00-03:00"
}
```

### `PUT /api/produtos/1/` (200 OK)
**Requisição:**
```json
{
  "nome": "Racao Golden Especial 15kg",
  "categoria": "racao",
  "preco": "189.90",
  "estoque": 8,
  "ativo": true
}
```
**Resposta:**
```json
{
  "id": 1,
  "nome": "Racao Golden Especial 15kg",
  "categoria": "racao",
  "preco": "189.90",
  "estoque": 8,
  "ativo": true,
  "criado_em": "2026-12-03T22:30:00-03:00"
}
```

### `PATCH /api/produtos/1/` (200 OK)
**Requisição:**
```json
{
  "preco": "169.90"
}
```
**Resposta:**
```json
{
  "id": 1,
  "nome": "Racao Golden Especial 15kg",
  "categoria": "racao",
  "preco": "169.90",
  "estoque": 8,
  "ativo": true,
  "criado_em": "2026-12-03T22:30:00-03:00"
}
```

### `POST /api/produtos/1/vender/` (200 OK / 409 Conflict)
**Requisição:**
```json
{
  "quantidade": 2
}
```
**Resposta:**
```json
{
  "id": 1,
  "nome": "Racao Golden Especial 15kg",
  "categoria": "racao",
  "preco": "169.90",
  "estoque": 6,
  "ativo": true,
  "criado_em": "2026-12-03T22:30:00-03:00"
}
```
**Resposta de estoque insuficiente (409 Conflict):**
```json
{
  "erro": "Estoque insuficiente para esta venda."
}
```

### `GET /api/produtos/resumo/` (200 OK)
**Resposta:**
```json
{
  "total_produtos": 1,
  "produtos_ativos": 1,
  "produtos_inativos": 0
}
```

### `DELETE /api/produtos/1/` (204 No Content)
**Resposta:** corpo vazio com status 204.