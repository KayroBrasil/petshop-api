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
<img width="458" height="563" alt="dbeaver_tabelas" src="https://github.com/user-attachments/assets/822c59ed-f012-4423-a91e-1154ca7d6f76" />

### Diagrama de relacionamentos (View Diagram)
<img width="855" height="603" alt="dbeaver_diagrama" src="https://github.com/user-attachments/assets/c8c498df-e9e7-446c-84a2-adc47494caa9" />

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
  "ativo": true,
  "fornecedor": 1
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
  "fornecedor": 1,
  "criado_em": "2026-12-14T21:50:51.509376-03:00"
}
```
**Print:**
<img width="1363" height="493" alt="image" src="https://github.com/user-attachments/assets/14e48236-8b93-40ea-b110-9f2ea69a15a0" />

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
    "fornecedor": 1,
    "criado_em": "2026-12-14T21:50:51.509376-03:00"
  }
]
```
**Print:**
<img width="1362" height="491" alt="image" src="https://github.com/user-attachments/assets/43da9065-06c6-4c8b-885f-57985e59104f" />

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
  "fornecedor": 1,
  "criado_em": "2026-12-14T21:50:51.509376-03:00"
}
```
**Print:**
<img width="1357" height="492" alt="image" src="https://github.com/user-attachments/assets/e90497e4-6a7e-4d2a-aa1c-b38804b83fbc" />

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
  "fornecedor": 1,
  "criado_em": "2026-12-14T21:50:51.509376-03:00"
}
```
**Print:**
<img width="1362" height="491" alt="image" src="https://github.com/user-attachments/assets/4e6939a7-1988-4517-a979-f186ca3f25ba" />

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
  "fornecedor": 1,
  "criado_em": "2026-12-14T21:50:51.509376-03:00"
}
```
**Print:**
<img width="1362" height="492" alt="image" src="https://github.com/user-attachments/assets/e729700e-9f8a-4efc-90ab-c1f907da2735" />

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
  "fornecedor": 1,
  "criado_em": "2026-12-14T21:50:51.509376-03:00"
}
```
**Print:**
<img width="1362" height="491" alt="image" src="https://github.com/user-attachments/assets/c67feb89-1b7e-4df5-af19-6f4afd862a10" />
**Resposta de estoque insuficiente (409 Conflict):**
```json
{
  "erro": "Estoque insuficiente para esta venda."
}
```
**Print:**
<img width="1356" height="491" alt="image" src="https://github.com/user-attachments/assets/0b6308d4-1e24-4322-8854-7a8984e2fb34" />

### `GET /api/produtos/resumo/` (200 OK)
**Resposta:**
```json
{
  "total_produtos": 1,
  "produtos_ativos": 1,
  "produtos_inativos": 0,
  "por_categoria": [
    {
      "categoria": "racao",
      "total": 1
    }
  ]
}
```
**Print:**
<img width="1361" height="492" alt="image" src="https://github.com/user-attachments/assets/cf161308-699a-4ca0-938f-631455b30e7f" />

### `DELETE /api/produtos/1/` (204 No Content)
**Resposta:** corpo vazio com status 204.
**Print:**
<img width="1360" height="492" alt="image" src="https://github.com/user-attachments/assets/12a3f18f-fbae-4645-970f-8522690b2ffd" />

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
```json
{
  "id": 2,
  "razao_social": "Distribuidora Pet Brasil Ltda",
  "cnpj": "12345678000190",
  "telefone": "86999990000",
  "email": "contato@petbrasil.com.br"
}
```
**Print:**
<img width="1361" height="487" alt="image" src="https://github.com/user-attachments/assets/a5f08cc7-9396-4b0f-9a7b-d6e69295646f" />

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
```json
{
  "id": 1,
  "data_venda": "2026-12-14T21:46:01.601336-03:00",
  "cliente_nome": "Maria Silva",
  "forma_pagamento": "pix",
  "valor_total": "179.90",
  "status": "paga"
}
```
**Print:**
<img width="1365" height="491" alt="image" src="https://github.com/user-attachments/assets/608bd178-ba23-4e76-b6f8-f9da3c7a4da3" />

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
```json
{
  "id": 1,
  "venda": 1,
  "produto": 1,
  "quantidade": 1,
  "preco_unitario": "179.90",
  "desconto": "0.00",
  "subtotal": "179.90"
}
```
**Print:**
<img width="1362" height="492" alt="image" src="https://github.com/user-attachments/assets/068dbe39-4d1f-49b5-9441-9d20ea212cde" />

### `DELETE /api/fornecedores/1/` (409 Conflict)
**Resposta:**
```json
{
  "erro": "Não é possível excluir este fornecedor porque existem produtos vinculados a ele."
}
```
**Print:**
<img width="1361" height="492" alt="image" src="https://github.com/user-attachments/assets/15d7e38e-ed14-4f04-a3d3-9bf189337330" />
