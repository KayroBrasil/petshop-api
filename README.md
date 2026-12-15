# API Pet Shop (Loja) — Grupo 09

## Integrantes
- Kayro Rafael Freitas Brasil (Líder / Integrador)
- Eneias Henrique Silva dos Santos (Modelagem)
- Rhouseanne Cristine Sousa Soares (API)
- Tereza Raquel Garrido de Jesus Pinheiro (Documentação)

## Sobre o Projeto
Esta API REST foi construída em Django e Django REST Framework para controlar o estoque de produtos de um pet shop. Ela permite cadastrar, listar, filtrar, atualizar e remover produtos de categorias como ração, brinquedos, higiene e acessórios. Também oferece uma rota de venda com baixa automática de estoque e bloqueio quando não há saldo suficiente.

## Como instalar e rodar

1. Clone o repositório:
```bash
git clone https://github.com/KayroBrasil/petshop-api.git
cd petshop-api
```

2. Copie o arquivo de variáveis de ambiente e defina suas senhas no `.env`:
```bash
cp .env.example .env
```

3. Suba o MySQL 8.4 no Docker e confirme que o container ficou `healthy`:
```bash
docker compose up -d
docker compose ps
```

4. Crie e ative o ambiente virtual (`venv`):
```bash
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
# source venv/bin/activate
```

5. Instale as dependências:
```bash
pip install -r requirements.txt
```

6. Aplique as migrations no MySQL:
```bash
python manage.py migrate
```

7. Crie um superusuário para o painel `/admin/`:
```bash
python manage.py createsuperuser
```

8. Inicie o servidor:
```bash
python manage.py runserver
```

## Diagrama ER

```mermaid
erDiagram
    FORNECEDOR ||--o{ PRODUTO : fornece
    VENDA ||--o{ ITEM_VENDA : contem
    PRODUTO ||--o{ ITEM_VENDA : compoe

    FORNECEDOR {
        int id PK
        string razao_social
        string cnpj UK
        string telefone
        string email
    }

    PRODUTO {
        int id PK
        string nome
        string categoria
        decimal preco
        int estoque
        boolean ativo
        datetime criado_em
        int fornecedor_id FK
    }

    VENDA {
        int id PK
        datetime data_venda
        string cliente_nome
        string forma_pagamento
        decimal valor_total
        string status
    }

    ITEM_VENDA {
        int id PK
        int venda_id FK
        int produto_id FK
        int quantidade
        decimal preco_unitario
        decimal desconto
        decimal subtotal
    }
```

## Entidades, Relacionamentos e `on_delete`

| Entidade | Campos Próprios | Relacionamentos | `on_delete` e Motivo |
| :--- | :--- | :--- | :--- |
| **Fornecedor** | `razao_social`, `cnpj` (`unique`), `telefone`, `email` | 1:N com `Produto` (`related_name="produtos"`) | — |
| **Produto** | `nome`, `categoria`, `preco`, `estoque`, `ativo`, `criado_em` | FK `fornecedor` → `Fornecedor` | `PROTECT` — impede apagar um fornecedor que ainda possui produtos vinculados (devolve `409`). |
| **Venda** | `data_venda` (auto), `cliente_nome`, `forma_pagamento`, `valor_total`, `status` | N:N com `Produto` via `ItemVenda` (`related_name="vendas"`) | — |
| **ItemVenda** | `quantidade`, `preco_unitario`, `desconto`, `subtotal` | FK `venda` → `Venda` (`itens`) e FK `produto` → `Produto` (`itens_venda`) | `CASCADE` em `venda` (remove os itens se a venda for apagada) e `PROTECT` em `produto` (preserva o histórico de vendas, devolvendo `409`). |

## Prints do DBeaver

### Tabelas criadas no MySQL
![Tabelas no DBeaver]

### Diagrama de relacionamentos (View Diagram)
![Diagrama no DBeaver]

## Endpoints da API

| Verbo | Rota | Descrição | Status de sucesso | Status de erro |
|---|---|---|---|---|
| `GET` | `/api/produtos/` | Lista todos os produtos (aceita `?categoria=` e `?ativo=`) | `200 OK` | — |
| `POST` | `/api/produtos/` | Cadastra um novo produto | `201 Created` | — |
| `GET` | `/api/produtos/{id}/` | Detalha um produto pelo ID | `200 OK` | — |
| `PUT` | `/api/produtos/{id}/` | Substitui todos os campos de um produto | `200 OK` | — |
| `PATCH` | `/api/produtos/{id}/` | Atualiza parcialmente um produto | `200 OK` | — |
| `DELETE` | `/api/produtos/{id}/` | Remove um produto | `204 No Content` | — |
| `POST` | `/api/produtos/{id}/vender/` | Baixa o estoque do produto (`409` se insuficiente) | `200 OK` | — |
| `GET` | `/api/produtos/resumo/` | Mostra contagem total, ativos e inativos (`@api_view`) | `200 OK` | — |
| `GET` / `POST` | `/api/fornecedores/` | Lista ou cadastra fornecedores | `200` / `201` | `400` |
| `GET` / `PUT` / `PATCH` / `DELETE` | `/api/fornecedores/{id}/` | Detalha, edita ou exclui fornecedor | `200` / `204` | `400`, `404`, `409` |
| `GET` / `POST` | `/api/vendas/` | Lista ou registra vendas | `200` / `201` | `400` |
| `GET` / `PUT` / `PATCH` / `DELETE` | `/api/vendas/{id}/` | Detalha, edita ou exclui venda | `200` / `204` | `400`, `404` |
| `GET` / `POST` | `/api/itens-venda/` | Lista ou adiciona itens a uma venda | `200` / `201` | `400` |
| `GET` / `PUT` / `PATCH` / `DELETE` | `/api/itens-venda/{id}/` | Detalha, edita ou exclui item de venda | `200` / `204` | `400`, `404` |
| `GET` | `/api/produtos/?fornecedor={id}` | Filtra produtos pelo ID do fornecedor | `200` | — |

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
  "criado_em": "2026-12-04T22:39:35.664261-03:00"
}
```
**Print:**
<img width="1360" height="492" alt="image" src="https://github.com/user-attachments/assets/40db02a0-498a-4666-93cb-955750406f7c" />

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
    "criado_em": "2026-12-04T22:39:35.664261-03:00"
  }
]
```
**Print:**
<img width="1362" height="492" alt="image" src="https://github.com/user-attachments/assets/25da26c0-9003-4547-81d3-a1beed20676d" />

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
  "criado_em": "2026-12-04T22:39:35.664261-03:00"
}
```
**Print:**
<img width="1363" height="496" alt="image" src="https://github.com/user-attachments/assets/976f8b59-7bc7-460b-82a3-d5cf6fc101e3" />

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
  "criado_em": "2026-12-04T22:39:35.664261-03:00"
}
```
**Print:**
<img width="1361" height="492" alt="image" src="https://github.com/user-attachments/assets/8fe2baaa-bf0b-4d6a-b82c-623d6f293588" />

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
  "criado_em": "2026-12-04T22:39:35.664261-03:00"
}
```
**Print:**
<img width="1365" height="491" alt="image" src="https://github.com/user-attachments/assets/e2668758-2144-4aea-bfca-356c208e46dd" />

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
  "criado_em": "2026-12-04T22:39:35.664261-03:00"
}
```
**Print:**
<img width="1362" height="490" alt="image" src="https://github.com/user-attachments/assets/b54d9d11-25f1-4031-8fde-a3ffcae5dce9" />
**Resposta de estoque insuficiente (409 Conflict):**
```json
{
  "erro": "Estoque insuficiente para esta venda."
}
```
**Print:**
<img width="1358" height="492" alt="image" src="https://github.com/user-attachments/assets/4fab0c3b-cb3b-4183-970a-5a69902afb1b" />

### `GET /api/produtos/resumo/` (200 OK)
**Resposta:**
```json
{
  "total_produtos": 1,
  "produtos_ativos": 1,
  "produtos_inativos": 0
}
```
**Print:**
<img width="1365" height="496" alt="image" src="https://github.com/user-attachments/assets/7c09927a-da5f-4e85-ba50-571e803ff6fa" />

### `DELETE /api/produtos/1/` (204 No Content)
**Resposta:** corpo vazio com status 204.
**Print:**
<img width="1365" height="491" alt="image" src="https://github.com/user-attachments/assets/6ee17b20-e2a8-4b88-ab31-f4be85f23e4e" />

### `POST /api/fornecedores/` (201 Created)
**Requisição:**
```json
{
  "razao_social": "Distribuidora Pet Brasil Ltda",
  "cnpj": "12345678000190",
  "telefone": "86999990000",
  "email": "contato@petbrasil.com.br"
}
```
**Resposta:**

**Print:**

### `POST /api/produtos/` (201 Created)
**Requisição:**
```json
{
  "nome": "Racao Golden 15kg",
  "categoria": "racao",
  "preco": "179.90",
  "estoque": 10,
  "ativo": true,
  "fornecedor": 1
}
```
**Resposta:**

**Print:**

### `POST /api/vendas/` (201 Created)
**Requisição:**
```json
{
  "cliente_nome": "Maria Silva",
  "forma_pagamento": "pix",
  "valor_total": "179.90",
  "status": "paga"
}
```
**Resposta:**

**Print:**

### `POST /api/itens-venda/` (201 Created)
**Requisição:**
```json
{
  "venda": 1,
  "produto": 1,
  "quantidade": 1,
  "preco_unitario": "179.90",
  "desconto": "0.00",
  "subtotal": "179.90"
}
```
**Resposta:**

**Print:**

### `DELETE /api/fornecedores/1/` (409 Conflict)
**Resposta:**
```json
{
  "erro": "Não é possível excluir este fornecedor porque existem produtos vinculados a ele."
}
```
**Print:**
