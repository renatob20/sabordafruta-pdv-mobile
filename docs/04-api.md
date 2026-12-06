# Contrato da API (v0.1)

Base: `http://<ip-do-computador>:8000`. Documentação interativa em `/docs` quando o servidor está rodando.
Valores monetários sempre em **centavos inteiros**.

## Implementado

### `GET /saude`
`{"status": "ok", "versao": "0.1.0"}` — o app usa para testar a conexão.

### `GET /produtos`
Lista o catálogo: `id`, `nome`, `tipo`, `sabor`, `preco_centavos`.

### `POST /vendas`
Registra uma venda. **Idempotente por `uuid`**: `201` na primeira vez, `200` com `"duplicada": true` nos
reenvios (nada é gravado de novo).

```json
{
  "uuid": "6f1c9a52-3d5e-4b1a-9a43-0f2d6c7e8a10",
  "operador": "ana",
  "device_id": "celular-caixa-1",
  "itens": [
    { "nome": "Sorvete / Açaí", "tipo": "Sorvete", "origem": "balanca_ocr",
      "peso_g": 450, "subtotal_centavos": 2475 },
    { "nome": "Picolé de Morango", "tipo": "Picolé", "origem": "manual",
      "quantidade": 2, "preco_unit_centavos": 400, "subtotal_centavos": 800 }
  ],
  "pagamentos": [
    { "pagante": 1, "forma": "pix", "valor_centavos": 2000 },
    { "pagante": 2, "forma": "dinheiro", "valor_centavos": 1275, "recebido_centavos": 2000 }
  ]
}
```

Resposta (`201`): a venda gravada, com `total_centavos: 3275` e `troco_centavos: 725`.

Regras (erro `422` quando violadas):

- A soma de `pagamentos[].valor_centavos` é igual ao total dos itens.
- Item com `origem = balanca_ocr`: o `subtotal_centavos` é o valor lido da balança e **não é recalculado**.
- Outros itens com `quantidade` e `preco_unit_centavos`: `subtotal = quantidade x preço`.
- Dinheiro: `recebido_centavos >= valor_centavos`; o troco é calculado pelo servidor.
- `recebido_centavos` só vale para dinheiro.

`forma`: `dinheiro | pix | credito | debito`.
`origem`: `manual | barcode | visual | balanca_ocr`.

### `GET /vendas/{uuid}`
Devolve a venda, ou `404`. O app usa para conferir se uma venda pendente já chegou.

## Planejado

| Rota | Uso |
|---|---|
| `POST /auth/login` | Usuário e senha do operador, devolve token. |
| `GET /produtos` com código de barras | Hoje a tabela `produtos` não tem `codigo_barras`. |
| `POST /vendas/{uuid}/cancelar` | Cancelamento com permissão e registro de quem cancelou. |
| `GET /vendas/{uuid}/comprovante` | Comprovante digital (HTML/QR). |
| `GET /caixa/fechamento` | Resumo do dia por operador e forma de pagamento. |
