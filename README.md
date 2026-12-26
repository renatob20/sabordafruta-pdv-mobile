# PDV Sabor da Fruta — Mobile

Aplicativo Android de caixa para a Sabor da Fruta (açaiteria e sorveteria).

**Meta:** uma venda em **15 a 30 segundos**, sem fila no caixa.

## Escopo da v1

- **Um celular Android**, que vende, guarda e fecha o caixa **sozinho**, sem depender do computador
  durante o expediente.
- **Self-service em um botão** (sorvete e açaí têm o mesmo preço por quilo): o operador digita o valor
  que a balança mostrou. O app **não recalcula o preço**; só avisa se o valor der um peso estranho.
- Catálogo com fotos reais (picolé, bolo, brigadeiro, bebidas): tocar, informar a quantidade, enviar ao carrinho.
- Pagamento em Pix, crédito, débito e dinheiro (com troco), com mais de uma forma e mais de um pagante.
- **Desconto** na hora de pagar (em R$, em % ou digitando o novo total), com motivo.
- **Desfazer** em 10 segundos e **cancelar** venda no próprio aparelho.
- **Fechamento do caixa** por turno e por dia, com resumo para compartilhar no WhatsApp.
- **Backup no Google Drive** e envio das vendas ao computador (botão "Enviar vendas") fora do expediente.
- O app só **registra** os pagamentos; não há integração com a maquininha.

Fica para depois da v1: leitura do visor da balança por câmera, código de barras, tablet e vários aparelhos.

## Estrutura

| Pasta | O que tem | Estado |
|---|---|---|
| `docs/` | Visão, arquitetura, plano, decisões, API e regras de negócio | atualizado para a v1 |
| `prototype/` | Protótipo HTML do fluxo de venda (**só demonstração**) | precisa das telas novas da v1 |
| `backend/` | API FastAPI + SQLite: venda com pagamento dividido, troco, envio sem duplicar | inicial, com testes (falta desconto, cancelamento, turno e envio em lote) |
| `mobile-android/` | App Android nativo (Kotlin) | a iniciar |

O sistema desktop atual (Python/Tkinter) continua no repositório
[SaborDaFruta-PDV](https://github.com/renatob20/SaborDaFruta-PDV). Este projeto reaproveita o banco SQLite
dele; veja `docs/05-analise-sistema-atual.md`.

## Rodando o backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q                                           # 52 testes
uvicorn app.main:app --host 0.0.0.0 --port 8000     # API em http://localhost:8000/docs
```

O banco fica em `backend/data/sabordafruta.db`. Para usar o banco do desktop atual, aponte a variável
`SABOR_DB_PATH` para o arquivo `acaiteria.db` **de uma cópia** (faça backup antes). O servidor só
acrescenta colunas e tabelas; não apaga nada.

## Regras que não mudam

1. **Dinheiro em centavos inteiros**, nunca `float`. R$ 32,75 em 2 pessoas = R$ 16,38 + R$ 16,37.
2. O valor do self-service é o da balança e **não é recalculado**.
3. A soma dos pagamentos tem que fechar exatamente com o total final da venda (já com desconto).
4. Cada venda nasce no celular com um `uuid`; enviar duas vezes não grava duas vezes.

Todas as regras de negócio da v1 estão em `docs/06-regras-de-negocio.md`.

## Próximos passos

Veja `docs/02-plano-por-etapas.md` e as pendências em `docs/03-decisoes-e-pendencias.md`.
