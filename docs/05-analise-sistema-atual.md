# Etapa 1 — Análise do SaborDaFruta-PDV

Base analisada: `renatob20/sabordafruta-pdv`, commit `930b9c8` ("versão ok - Falta imprimir PDF"). 53 arquivos Python.
Não analisei o arquivo `acaiteria.db` real (não está no repositório). O esquema abaixo vem do código.

## 1. Como o sistema é hoje

- Desktop em Tkinter/ttkbootstrap, SQLite em `database/acaiteria.db`, senhas com bcrypt.
- Telas: login, dashboard, vendas, produtos, estoque, usuários, ponto, relatórios.
- Cupom: impressora térmica ESC/POS (`utils/thermal_printer.py`, depende de `win32print`) e cupom digital em HTML com QR Code (`utils/cupom_digital.py`).
- `cupom_digital.py` já sobe um servidor HTTP em `0.0.0.0:8080` servindo os cupons.

### Tabelas em uso (esquema de `database/db.py`)

| Tabela | Colunas principais |
|---|---|
| `usuarios` | id, nome_completo, cpf (UNIQUE), celular, display_name, username (UNIQUE), password (BLOB bcrypt), role (admin/operador) |
| `produtos` | id, nome, tipo, sabor, preco, estoque |
| `vendas` | id, tipo_produto, data_venda, operador (texto), forma_pagamento (texto), valor_recebido, troco, total |
| `venda_items` | id, venda_id, produto_id, produto_nome, tipo, quantidade (INTEGER), peso_kg, preco_unitario, subtotal |
| `ponto_batidas` | id, funcionario_id, tipo, timestamp |

## 2. Achados que afetam o plano

**Críticos (resolver antes da API)**

1. **Dois esquemas conflitantes de `vendas`.** `db.py` e `ui/vendas_ui.py` usam `total / valor_recebido / troco`. `models/sales_model.py` cria outra versão (`valor_total, valor_unit, sabor, quantidade, observacoes`). Como é `CREATE TABLE IF NOT EXISTS`, vale a que rodar primeiro. O código legado (`controllers/sales_controller.py` e `views/sales_view.py`, esta em PySide6) insere em colunas que podem não existir. A venda real é a de `vendas_ui._finalizar_venda`.
2. **Regra de negócio dentro da tela.** `ui/vendas_ui.py` (953 linhas) calcula subtotal, troco e grava venda + itens direto com SQL. `ui/relatorios_ui.py`, `ui/estoque_ui.py` e `ui/bater_ponto_ui.py` também misturam SQL com interface. É aqui que está o trabalho de extração para `services/`.
3. **Caminhos diferentes para o banco.** `db.py` usa caminho absoluto. `products_db.py`, `models/*` e `views/sales_view.py` usam `database/acaiteria.db` relativo ao diretório atual, o que pode abrir outro arquivo. A API precisa de um único ponto de conexão.
4. **`services/auth_service.py` está quebrado.** Usa a coluna `senha`, mas o esquema atual tem `password`. O login que funciona é `controllers/login_controller.py`; usar este como base.
5. **Pagamento dividido não existe.** `vendas.forma_pagamento` é um texto único por venda. Precisa de tabela própria de pagamentos.
6. **Sem identificador único de venda.** Sem UUID não dá para sincronizar offline sem duplicar.

**Importantes**

7. Não encontrei baixa de estoque ao finalizar a venda (só `SELECT` em `produtos`). Se o estoque é controlado, vale confirmar onde ele diminui.
8. Venda por peso hoje calcula `peso × preço/kg` (sorvete cadastrado a R$ 55,00). No novo fluxo o valor vem da balança. O item precisa aceitar subtotal informado e `origem` (manual / balança OCR). `venda_items.quantidade` é INTEGER e fica nulo nos itens por peso.
9. Não há tabela de caixa (abertura, fechamento, sangria), embora o plano cite controle de caixa.
10. `get_connection()` não ativa WAL nem `foreign_keys`, e a gravação da venda não tem tratamento de falha parcial além do `try` geral.
11. Usuário padrão `admin / 1234` é criado se a tabela estiver vazia. A API deve exigir troca de senha.
12. Dados da empresa (nome, CNPJ de exemplo, endereço, telefone) estão fixos no código de `_finalizar_venda`.
13. Porta 8080 já é usada pelo servidor de cupons. A FastAPI deve usar outra (ex.: 8000) ou absorver esse servidor.

**Higiene do repositório**

- `utils/window_manager.py` e `utils/data_sync.py` são idênticos.
- `database/db copy.py`, `scripts/fix_*`, `database/fix_*`, `temp_flags/`, `cupom_venda_1.txt` e `build_fixed.py` são resíduos ou ferramentas pontuais.
- Não há `requirements.txt` nem testes automatizados (só `scripts/test_bater_ponto.py`).

## 3. Mapa de reaproveitamento

| Origem atual | Destino | Ação |
|---|---|---|
| `database/db.py` (`ensure_schema`, `get_connection`) | `database/` | Manter como única fonte do esquema e da conexão. Adicionar WAL, `foreign_keys` e migrações versionadas. |
| `controllers/login_controller.py` | `backend/services/auth_service.py` | Reaproveitar a verificação bcrypt. Emitir token para o app. Descartar `services/auth_service.py` e `controllers/user_controller.py`. |
| `ui/vendas_ui.py` (`_load_produtos`, `adicionar_ao_carrinho`, `_finalizar_venda`, troco) | `backend/services/sales_service.py`, `products_service.py` | Extrair a lógica pura (subtotal, troco, gravação em transação). A tela passa a chamar o serviço. |
| `ui/vendas_ui.py` (`brl_format`, `parse_brl_to_float`, `parse_peso_kg_input`) | `backend/utils/` | Mover como estão. |
| `database/products_db.py`, `models/produto_model.py`, `controllers/produto_controller.py` | `backend/repositories/products_repository.py` | Unificar em um só repositório. |
| `ui/relatorios_ui.py` (consultas) | `backend/services/reports_service.py` | Extrair as consultas. A tela só exibe. |
| `utils/cupom_digital.py` | `backend/services/receipt_service.py` | Reaproveitar a geração do HTML/QR; servir pela API em vez de servidor separado. |
| `utils/thermal_printer.py` | `desktop/` | Fica no computador (depende de `win32print`). |
| `models/sales_model.py`, `controllers/sales_controller.py`, `views/sales_view.py`, `app.py` | — | Legado: arquivar depois de confirmar que nada os importa. |
| Telas `ui/*` restantes | `desktop/` | Permanecem. |

## 4. Esquema alvo (migração aditiva, sem perder dados)

```sql
-- vendas: identificação, sincronização e auditoria
ALTER TABLE vendas ADD COLUMN uuid TEXT;
ALTER TABLE vendas ADD COLUMN origem TEXT DEFAULT 'desktop';   -- desktop | mobile
ALTER TABLE vendas ADD COLUMN device_id TEXT;
ALTER TABLE vendas ADD COLUMN status TEXT DEFAULT 'concluida'; -- concluida | cancelada
ALTER TABLE vendas ADD COLUMN criada_no_dispositivo_em TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS ux_vendas_uuid ON vendas(uuid);

-- itens: valor informado (balança) e origem da leitura
ALTER TABLE venda_items ADD COLUMN origem TEXT DEFAULT 'manual'; -- manual | barcode | visual | balanca_ocr

-- pagamentos divididos
CREATE TABLE IF NOT EXISTS venda_pagamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    venda_id INTEGER NOT NULL REFERENCES vendas(id),
    forma TEXT NOT NULL,              -- dinheiro | pix | credito | debito
    valor REAL NOT NULL,
    troco REAL DEFAULT 0
);

-- operadores/dispositivos autorizados
CREATE TABLE IF NOT EXISTS dispositivos (
    id TEXT PRIMARY KEY, nome TEXT, ativo INTEGER DEFAULT 1, criado_em TEXT
);
```

As colunas antigas (`forma_pagamento`, `valor_recebido`, `troco`) permanecem para o histórico e para os relatórios atuais. Vendas novas gravam também em `venda_pagamentos`.

## 5. Endpoints mínimos da API (Etapa 2/3)

| Método | Rota | Uso |
|---|---|---|
| POST | `/auth/login` | usuário e senha → token |
| GET | `/produtos` | catálogo com preços e códigos de barras |
| POST | `/vendas` | recebe a venda com `uuid`; idempotente (mesmo `uuid` devolve a venda já gravada) |
| GET | `/vendas/{uuid}` | consulta e conferência de sincronização |
| GET | `/vendas/{uuid}/cupom` | cupom digital HTML |
| GET | `/saude` | teste de conexão do app |

Falta no cadastro um campo de código de barras em `produtos` (ainda não existe) para a leitura de refrigerantes e águas.

## 6. Ordem recomendada

1. Congelar uma cópia do `.db` real e rodar o inventário no banco para confirmar o esquema verdadeiro.
2. Criar testes de caracterização do que existe hoje (login, finalizar venda, relatório do dia).
3. Criar `backend/` com repositório e serviços; migrar `vendas_ui` para chamar `sales_service`, sem mudar o comportamento.
4. Aplicar a migração aditiva da seção 4.
5. Subir a FastAPI sobre os mesmos serviços e testar com `curl`/Postman antes de começar o Android.
