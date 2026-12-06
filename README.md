# PDV Sabor da Fruta — Mobile

Aplicativo Android de caixa para a Sabor da Fruta (açaiteria e sorveteria), integrado a um computador que
funciona como servidor da loja.

**Meta:** uma venda em **15 a 30 segundos**, sem fila no caixa.

- O operador abre a câmera ou toca na foto do produto, informa a quantidade e envia ao carrinho.
- Sorvete por peso: a câmera lê o **valor que a balança já calculou** no visor. O app não recalcula o preço.
- Pagamento em Pix, cartão e dinheiro (com troco), com mais de uma forma e mais de um pagante na mesma venda.
- O app só **registra** os pagamentos; ele não se integra à maquininha Mercado Pago.

## Estrutura

| Pasta | O que tem | Estado |
|---|---|---|
| `docs/` | Visão, arquitetura, plano por etapas, decisões e contrato da API | pronto |
| `prototype/` | Protótipo HTML do fluxo de venda (**só demonstração**, nada é gravado) | pronto |
| `backend/` | API FastAPI + SQLite: venda com pagamento dividido, troco e envio sem duplicar | **inicial, com testes** |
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
acrescenta colunas e a tabela `venda_pagamentos`; não apaga nada.

## Regras que não mudam

1. **Dinheiro em centavos inteiros**, nunca `float`. R$ 32,75 em 2 pessoas = R$ 16,38 + R$ 16,37.
2. O valor de sorvete lido da balança **não é recalculado** (`origem = balanca_ocr`).
3. A soma dos pagamentos tem que fechar exatamente com o total da venda.
4. Cada venda nasce no celular com um `uuid`; enviar duas vezes não grava duas vezes.

## Próximos passos

Veja `docs/02-plano-por-etapas.md`. Em resumo: validar o OCR do visor com fotos reais, criar o app Android
com caixa manual, depois código de barras, balança, pagamento e sincronização.
