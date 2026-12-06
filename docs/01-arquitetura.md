# Arquitetura

```mermaid
flowchart LR
  subgraph Celular["Celular Android (operador)"]
    UI["Telas: catálogo, carrinho, pagamento"]
    CAM["Câmera: código de barras, visor da balança"]
    ROOM[("Banco local\nfila de vendas pendentes")]
    UI --> ROOM
    CAM --> UI
  end
  subgraph PC["Computador da loja"]
    API["API FastAPI"]
    DB[("SQLite (WAL)")]
    DESK["Sistema desktop atual\nrelatórios e cadastro"]
    API --> DB
    DESK --> DB
  end
  ROOM -- "Wi-Fi da loja\nPOST /vendas (uuid)" --> API
```

## Decisões

| Decisão | Motivo |
|---|---|
| **Android nativo** (Kotlin, Jetpack Compose, CameraX, ML Kit) | Câmera e OCR são o centro do produto e precisam ser rápidos e confiáveis. WebView não serve para isso. |
| **Servidor Python (FastAPI)** no computador da loja | Reaproveita o sistema atual (Python/SQLite) e a regra de venda fica em um lugar só. |
| **Celular nunca abre o arquivo do banco** | Só a API grava no SQLite: evita corrupção e problemas de concorrência. |
| **SQLite em modo WAL** | Leituras do desktop e gravações da API ao mesmo tempo, com `busy_timeout`. |
| **Dinheiro em centavos inteiros** | Divisão e troco fecham sempre ao centavo. |
| **`uuid` gerado no celular** | Reenviar uma venda (rede instável) não a duplica. A API devolve `200` com a venda já gravada. |
| **Fila local no celular (Room)** | Sem Wi-Fi a venda não se perde; é enviada quando a rede volta. |
| **Valor da balança não é recalculado** | Regra do negócio: a balança calcula o preço final com todos os itens. |
| **Banco legado preservado** | Só se **acrescentam** colunas e a tabela `venda_pagamentos`. Relatórios antigos continuam lendo `vendas.total` em reais. |

## Camadas do backend

```
backend/app/
├── main.py                    # rotas HTTP (FastAPI)
├── schemas.py                 # formato dos dados que entram e saem
├── money.py                   # centavos: divisão igual, troco, formatação
├── db.py                      # conexão SQLite e migração aditiva
└── services/sales_service.py  # regras da venda (sem depender do FastAPI)
```

`services/` não importa FastAPI, para o desktop atual poder usar o mesmo código quando for refatorado.

## Segurança (a fazer antes de usar na loja)

- Login por operador com token (`/auth/login`), reaproveitando o bcrypt do desktop.
- A API só escuta na rede local, em Wi-Fi separado do Wi-Fi dos clientes.
- Trocar a senha padrão `admin / 1234` do desktop.
- Backup automático do banco antes de migrações.
