# Contrato da API

Base: `http://<endereço-do-computador>:8000`. Documentação interativa em `/docs` quando o servidor está
rodando. Valores monetários sempre em **centavos inteiros**.

Na v1 o celular vende sem o computador e envia tudo **em lote, fora do expediente**. A API existente
(`POST /vendas`) continua valendo; o envio em lote é a próxima etapa (M6).

## Implementado (v0.1)

### `GET /saude`
`{"status": "ok", "versao": "0.1.0"}` — o app usa para saber se achou o computador.

### `GET /produtos`
Lista o catálogo: `id`, `nome`, `tipo`, `sabor`, `preco_centavos`.

### `POST /vendas`
Registra uma venda. **Idempotente por `uuid`**: `201` na primeira vez, `200` com `"duplicada": true` nos
reenvios.

```json
{
  "uuid": "6f1c9a52-3d5e-4b1a-9a43-0f2d6c7e8a10",
  "operador": "ana",
  "device_id": "celular-caixa-1",
  "itens": [
    { "nome": "Self-service", "tipo": "Sorvete", "origem": "balanca_ocr",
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
- Item com `origem = balanca_ocr`: o `subtotal_centavos` é o valor da balança e **não é recalculado**.
- Outros itens com `quantidade` e `preco_unit_centavos`: `subtotal = quantidade × preço`.
- Dinheiro: `recebido_centavos >= valor_centavos`; o troco é calculado pelo servidor.
- `recebido_centavos` só vale para dinheiro.

`forma`: `dinheiro | pix | credito | debito`.
`origem`: `manual | barcode | visual | balanca_ocr`.

### `GET /vendas/{uuid}`
Devolve a venda, ou `404`.

## A fazer na v1 (M6)

### Mudanças em `POST /vendas` e no esquema

| Campo | Motivo |
|---|---|
| `origem = balanca_digitada` (novo valor) | Self-service com valor digitado pelo operador (não recalcula). |
| `total_bruto_centavos`, `desconto_centavos`, `desconto_motivo` | Desconto na hora de pagar. Os pagamentos fecham com o total **final** (bruto − desconto). |
| `status` (`concluida` / `cancelada`), `cancelada_em`, `cancelamento_motivo` | Cancelamento no aparelho. |
| `turno_uuid` | Liga a venda ao turno. |

### `POST /sincronizacao`
Recebe o lote do dia. Idempotente por `uuid` de cada item.

```json
{
  "device_id": "celular-caixa-1",
  "enviado_em": "2026-12-26T19:40:00-03:00",
  "turnos": [ { "uuid": "...", "operador": "ana", "aberto_em": "...", "fechado_em": "...",
                "ajustes": [ { "fechado_em": "...", "motivo": "cancelamento" } ] } ],
  "vendas": [ { "...": "mesmo formato de POST /vendas, com desconto e turno_uuid" } ],
  "cancelamentos": [ { "venda_uuid": "...", "cancelado_em": "...", "motivo": "..." } ]
}
```

Resposta: um resultado por item (`aceito`, `duplicado` ou `erro` com a mensagem), para o app marcar o que
já foi enviado e repetir só o que falhou.

### `GET /catalogo?versao=<n>`
Produtos, preços e preço por quilo do self-service. O app baixa ao enviar as vendas.

### Chave do aparelho
Cada aparelho envia `device_id` e uma chave (cabeçalho) cadastrada no computador. Sem usuário e senha na v1.

## Depois da v1

| Rota | Uso |
|---|---|
| `GET /vendas/{uuid}/comprovante` | Comprovante digital (HTML/QR). |
| `GET /caixa/fechamento` | Consulta do fechamento no computador. |
| `POST /auth/login` | Quando houver mais de um perfil e PIN. |
