# Arquitetura

O app é **offline-first**: tudo o que o caixa precisa funciona dentro do celular. O computador só recebe as
vendas e manda os preços, fora do expediente.

```mermaid
flowchart LR
  subgraph Celular["Celular Android (único aparelho)"]
    UI["Telas: venda, pagamento, turno"]
    ROOM[("Banco local\nvendas, turnos, catálogo")]
    UI --> ROOM
  end
  DRIVE[("Google Drive\nbackup diário")]
  subgraph PC["Computador da loja (ligado fora do expediente)"]
    API["API FastAPI"]
    DB[("SQLite (WAL)")]
    DESK["Sistema desktop atual\nrelatórios e cadastro"]
    API --> DB
    DESK --> DB
  end
  ROOM -- "Internet: arquivo do dia" --> DRIVE
  ROOM -- "Mesmo Wi-Fi: Enviar vendas\n(lote com uuid)" --> API
  API -- "Catálogo e preços novos" --> ROOM
```

## Decisões

| Decisão | Motivo |
|---|---|
| **Android nativo** (Kotlin, Jetpack Compose, Room) | Funciona sem rede, é rápido e deixa a câmera para depois sem refazer nada. |
| **Banco local no celular é a fonte da verdade durante o dia** | O computador está desligado no expediente. |
| **Envio em lote, idempotente** | Cada venda, cancelamento e turno tem `uuid`; enviar duas vezes não grava duas vezes. |
| **Backup no Google Drive** | Reduz o risco de perder as vendas do dia se o aparelho quebrar antes do envio. O resumo do turno no WhatsApp guarda pelo menos os totais. |
| **Computador achado pela mesma rede Wi-Fi** | Decidido com o cliente. O dev escolhe entre IP reservado no roteador ou um nome na rede. |
| **Servidor Python (FastAPI)** | Reaproveita o sistema atual (Python/SQLite) e mantém a regra de venda em um lugar só. |
| **Celular nunca abre o arquivo do banco do computador** | Só a API grava no SQLite. |
| **SQLite em modo WAL** | O desktop lê enquanto a API grava. |
| **Dinheiro em centavos inteiros** | Divisão, desconto e troco fecham sempre ao centavo. |
| **Valor da balança não é recalculado** | A balança calcula o preço final com todos os itens. |
| **Banco legado preservado** | Só se **acrescentam** colunas e tabelas. Relatórios antigos continuam lendo `vendas.total` em reais. |

## Camadas do backend

```
backend/app/
├── main.py                    # rotas HTTP (FastAPI)
├── schemas.py                 # formato dos dados que entram e saem
├── money.py                   # centavos: divisão igual, troco, formatação
├── db.py                      # conexão SQLite e migração aditiva
└── services/sales_service.py  # regras da venda (sem depender do FastAPI)
```

## Segurança

- A API só escuta na rede local e só é usada fora do expediente.
- Cada aparelho se identifica com `device_id` (e uma chave, a definir) ao enviar vendas.
- **Na v1 não há PIN**: o único perfil é administrador e cancela sem senha. O risco é aceito pela loja; o
  fechamento mostra todos os cancelamentos e descontos. PIN fica para quando houver mais de um perfil.
- Backup do banco do computador antes de cada migração.
- O desktop atual cria o usuário `admin / 1234`: trocar a senha.
