# 06 · Contrato de dados (JSON que alimenta cada HTML)

Os HTMLs não consultam banco. Cada um recebe um objeto `window.DASH_DATA`, injetado no ponto marcado no arquivo:

```html
<!-- ===== PONTO DE INJEÇÃO DOS DADOS REAIS ===== ... -->
<script>window.DASH_DATA = { ... };</script>
```

Sem esse objeto, a página usa dados fictícios e mostra o selo "Dados fictícios". **Cada aba tem seu próprio formato** (seções A e B).

Regras comuns:
- Números como número, nunca string. Dado inexistente = `null` (o HTML mostra "–"); nunca 0 inventado.
- Nunca enviar percentuais prontos para serem somados: enviar numerador e denominador.
- Nunca renomear campo sem atualizar este documento e o HTML juntos.

---

## A. Dash principal (`visao_geral_brasil.html`: Brasil, Gerência, Grupo/Marca, Promoção, Cancelamentos)

**Grão:** loja × dia, em formato colunar (um array por métrica, posição = `loja × n_days + dia`). Todas as abas, granularidades (ano/mês/semana/dia/livre) e filtros (inclusive Shop ID) saem desse único bloco.

```jsonc
{
  "meta": {
    "is_dummy": false,
    "start": "2025-01-01",          // primeiro dia da série
    "n_days": 706,                  // até hoje (último dia = hoje, D0 parcial)
    "updated_at": "2026-12-07T14:20:00",
    "d0_until": "14:20",            // hora da última carga D0 (dia de hoje)
    "reasons": ["Motivo 1", "Motivo 2", "Motivo 3", "Motivo 4", "Motivo 5", "Outros"] // top 5 motivos + Outros; ordem de cr0..cr5
  },
  "shops": [{
    "shop_id": "5764608...", "shop_name": "...",
    "group_name": "...", "brand_name": "...", "tier": 1,
    "state": "SP", "city_name": "São Paulo", "county_name": "São Paulo - Zona Sul",
    "batch": "Lançamento 07/04/25",           // a partir de county_launch_date
    "manager": "...", "bd": "...", "culinary": "...",
    "ka_type": "ka", "ka_desc": "Sim",       // ka_descentralizado
    "is_open": 1, "is_zazu": 0,
    "lead_date": "2025-02-10", "signed_date": "2025-03-01", "rtbo_date": "2025-03-20", "first_online_date": "2025-04-07"  // null quando não aconteceu
  }],
  "metrics": {                      // cada array tem shops.length × n_days posições; null = sem dado
    "orders": [], "promo_orders": [], "gmv": [], "cancel": [], "bad": [],
    "rn": [], "rd": [],             // reliability: real_open_mins, set_duration_mins
    "onm": [],                      // minutos online no dia (para o Stable: 15h+ online e 3+ pedidos no período)
    "o10": [], "o60": [], "burn": [],
    "on": [], "eff": [], "promo": [],   // 0/1 no dia: online, effective online, promoção ativa
    "exp": [], "enter": [], "cart": [], "click": [], "pay": [], "cu": [],   // funil de tráfego
    "cr0": [], "cr1": [], "cr2": [], "cr3": [], "cr4": [], "cr5": []        // cancelados por motivo (ordem de REASONS no HTML)
  },
  "city_totals": { "São Paulo": [/* n_days valores: pedidos da plataforma, todos os segmentos */] }
}
```

### Hoje (último dia da série)
Só `orders` (D0, até `d0_until`), `on` (`status_online` D0) e `onm` (`shop_online_duration_min` D0) vêm preenchidos; os demais = `null`.

### Mapeamento (KA Controle Interno, por `shop_id` e `date_ref`)
`orders`=complete_orders · `promo_orders`=special_dish_ord_num (a confirmar) · `gmv`=gmv · `cancel`=cancelled_orders_bduty · `bad`=bad_rating_order_cnt_b · `rn`=real_open_mins · `rd`=set_duration_mins · `onm`=minutos online no dia (campo a confirmar na Controle Interno; na D0 = `shop_online_duration_min`) · `o10`=orders_o10 · `o60`=orders_o60 · `burn`=r_burn · `on`=is_online · `eff`=is_effective_online · `promo`=promoção ativa no dia (a confirmar) · tráfego = `*_user_cnt_app` · `cr0..cr5` = base de cancelamento **no nível pedido**: filtrar `duty_responsability = B-duty`, classificar o motivo e **contar pedidos** por loja × dia × motivo · `state` = de-para cidade→UF · `batch` = `county_launch_date` · `is_zazu` · `ka_descentralizado` · `is_open`.

### ⚠ Limite de tamanho (medido em 30/12/2026)
Loja × dia é o formato mais flexível, mas **não cabe num HTML com dados reais**: ~23 mil lojas × 706 dias × 25 métricas ≈ 400 milhões de números. Caminhos (escolher com o time de dados):
1. **Gerar o HTML recortado por pedido** (decisão para começar): 90 dias e uma gerência por arquivo. O gerador mede o JSON compacto final: até 25 MB publica; de 25 a 40 MB exige revisão explícita; acima de 40 MB bloqueia. O teste sintético mostrou 3 mil lojas × 60 dias = 17,70 MB e 5 mil × 90 dias = 43,16 MB. Não usar uma regra só de lojas × dias, porque cada loja-dia expande em 26 arrays e a página cria cópias em `Float32Array`.
2. **Pré-agregar** dias antigos em meses (mudança no HTML: somar meses para Ano/Mês e dias só para Semana/Dia).
3. **Consulta em servidor** (BI/Data E) no lugar de dados embutidos.

### Checagens
- `SUM(orders)` do período = Data E com os mesmos filtros (is_open = 1 por padrão).
- Signed/RTBO no último dia = contagens oficiais.
- Soma de `cr0..cr5` = `cancel` (cancelados B-duty) em toda loja × dia. Se não bater, a aba mostra a diferença na coluna "Sem motivo"; investigar antes de publicar.

---

## B. Agora (D0) (`agora_d0.html`)

**Fonte única:** D0_Real_Time (campos oficiais no doc 03). Três blocos:

| Bloco | Grão | Para quê |
|---|---|---|
| `shops` | 1 objeto por loja dos segmentos em `meta.shop_segments` (padrão ka + cka) que aparece hoje **ou** em D-7 | cards, gráficos por hora, cidade, mapa de calor, marca → loja |
| `seg_city` | cidade × segmento (**todos** os segmentos) | Share KA, share por segmento |
| `daily` | cidade × segmento, pedidos dos últimos 8 dias | tabela por dia e segmento |

```jsonc
{
  "meta": {
    "is_dummy": false,
    "ref_date": "2026-11-17",            // hoje
    "compare_date": "2026-11-10",        // hoje − 7 (mesmo dia da semana)
    "updated_at": "2026-11-17T14:20:00", // hora da carga
    "last_hour": 14,                     // H = maior hh com dado hoje
    "last_full_hour": 13,                // F = última hora completa (se a carga foi às hh:00 exato, F = H)
    "refresh_hours": 2,
    "shop_segments": ["ka", "cka"],      // segmentos detalhados por loja
    "ka_segments": ["ka"],               // segmentos somados no Share KA (decidido: só ka)
    "dates": ["2026-11-10", "...", "2026-11-17"]  // 8 dias, o último = hoje
  },
  "shops": [
    {
      "shop_id": "5764608591080981700",
      "shop_name": "Brasa Burger Sao Paulo 01",
      "brand_name": "Brasa Burger",
      "city_name": "SAO PAULO",
      "bd_user_name": "ana.prado",
      "segmentation": "ka",
      "t_on":  [/* H+1 valores 0/1: status_online hoje, hh 0..H (sem linha = 0) */],
      "t_ord": [/* H+1 valores: order_cnt hoje por hora */],
      "t_min": [/* H+1 valores: shop_online_duration_min hoje por hora */],
      "w_on":  [/* 24 valores 0/1: D-7 */],
      "w_ord": [/* 24 valores: order_cnt D-7 */],
      "w_min": [/* 24 valores: shop_online_duration_min D-7 */]
    }
  ],
  "seg_city": [
    {"city_name": "SAO PAULO", "segmentation": "other sme",
     "t_ord": [/* H+1 */], "t_onl": [/* H+1: lojas online por hora */],
     "w_ord": [/* 24 */],  "w_onl": [/* 24 */]}
  ],
  "daily": [
    {"city_name": "SAO PAULO", "segmentation": "ka", "orders": [/* 8 valores alinhados a meta.dates; hoje = até H */]}
  ]
}
```

### Pseudo-SQL

```sql
-- shops: hoje e D-7 por loja e hora (só segmentos detalhados)
SELECT stat_date, CAST(hh AS INT) AS hh, shop_id, shop_name, brand_name, city_name, bd_user_name, segmentation,
       MAX(status_online) AS online, SUM(order_cnt) AS orders, SUM(shop_online_duration_min) AS mins
FROM d0_real_time
WHERE stat_date IN (:hoje, :hoje_menos_7) AND segmentation IN ('ka','cka')
GROUP BY 1,2,3,4,5,6,7,8;
-- pivotar por loja: hoje → t_on/t_ord/t_min (0..H); D-7 → w_on/w_ord/w_min (0..23); hora sem linha = 0

-- seg_city: todos os segmentos
SELECT stat_date, CAST(hh AS INT) AS hh, city_name, segmentation,
       SUM(order_cnt) AS orders, COUNT(DISTINCT CASE WHEN status_online = 1 THEN shop_id END) AS online
FROM d0_real_time WHERE stat_date IN (:hoje, :hoje_menos_7) GROUP BY 1,2,3,4;

-- daily: últimos 8 dias
SELECT stat_date, city_name, segmentation, SUM(order_cnt) AS orders
FROM d0_real_time WHERE stat_date BETWEEN :hoje_menos_7 AND :hoje GROUP BY 1,2,3;
```

**Como achar F:** se `updated_at` tem minutos > 0 (ex.: 14:20), a hora `H = 14` está em andamento e `F = 13`. Se a carga foi exatamente às 14:00 e a hora 14 não tem linhas, `H = F = 13`.

### Tamanho
~40 números por loja. 25 mil lojas ka/cka ≈ 1 milhão de números ≈ 4–5 MB. **Não** colocar todos os segmentos em `shops` (115 mil+ lojas online/dia deixaria o arquivo com dezenas de MB): os outros segmentos entram só em `seg_city`.

### Checagens antes de injetar
- Σ `t_ord` de todas as lojas = `SUM(order_cnt)` da D0 hoje para ka + cka.
- Σ `t_ord` de `seg_city` = `SUM(order_cnt)` da D0 hoje (todos os segmentos) = "Total" do painel atual.
- Lojas online hoje (alguma hora) = "# Online" do painel atual, por cidade.
- `last_hour` = maior `hh` de hoje; arrays com os tamanhos certos (H+1 e 24).

---

## C. RTBO (`rtbo.html`) — descontinuada em 07/12/2026, mantida como referência

**Grão:** uma linha por **loja signed** no último dia da KA Controle Interno.

```jsonc
{
  "meta": {
    "is_dummy": false,
    "data_until": "2026-11-16",              // último date_ref
    "updated_at": "2026-11-17T06:00:00",
    "tasks": ["menu","avatar","open_time","prep_time","storefront","category","phone","bank","dine_in"]  // ordem do array tasks
  },
  "shops": [
    {
      "shop_id": "5764608...", "shop_name": "Brasa Burger - Sao Paulo 01",
      "group_name": "Grupo Brasa", "brand_name": "Brasa Burger", "tier": 1,
      "city_name": "SAO PAULO", "county_name": "SAO PAULO - Zona Sul",
      "manager": "Mariana Lopes", "bd": "Ana Prado", "culinary": "Hambúrguer",
      "rtbo": 1,                 // is_didi_rtbo
      "online": 1,               // is_online no último dia
      "signed_date": "2026-03-02",  // DATE(signed_local_time)
      "tasks": [1,1,1,1,0,1,1,1,1], // 1 concluída · 0 pendente · null sem dado (ordem de meta.tasks)
      "items": 84,               // available_item_num
      "pic_items": 80            // available_pic_item_num
    }
  ]
}
```

### Pseudo-SQL

```sql
SELECT shop_id, shop_name, grupo AS group_name, brand_name, tier, city_name, county_name,
       manager, bd_user_name AS bd, main_category_opencheck AS culinary,
       is_didi_rtbo AS rtbo, is_online AS online, DATE(signed_local_time) AS signed_date,
       is_opencheck_set_menu_task, is_opencheck_set_head_diagram, is_opencheck_set_open_time,
       is_opencheck_set_mealprep_time, is_opencheck_set_storefront_photo, is_opencheck_set_category,
       is_opencheck_set_phone, is_opencheck_set_bank_card, is_opencheck_set_delivery_type,
       available_item_num AS items, available_pic_item_num AS pic_items
FROM ka_controle_interno
WHERE date_ref = :ultimo_dia AND is_didi_sign = 1;
-- montar "tasks" como array na ordem de meta.tasks (manter null quando a task vier nula)
```

### Tamanho e checagens
- ~25 mil lojas × ~20 campos ≈ 3–4 MB.
- `COUNT(shops)` = Signed oficial do dia; `SUM(rtbo)` = RTBO oficial (17.401 no print de 17/11).
- Toda loja pendente com dado deve ter alguma task 0 **ou** entrar em "todas as tasks OK": conferir o tamanho desse grupo e levar ao time se for grande.

---

## D. Self-Service (`selfservice.html`) — descontinuada em 07/12/2026 (menu aponta para o Self-Service do Data E)

**Grão:** atributos por loja (fotografia do último dia) + fatos por loja × período (meses e semanas), em formato colunar.

```jsonc
{
  "meta": {
    "is_dummy": false,
    "date_ref": "2026-11-16",                 // último dia da base (Database)
    "updated_at": "2026-11-17T06:00:00",
    "periods": [                              // meses (o atual parcial) e semanas fechadas
      {"id": "2026-09", "type": "month", "label": "2026-09"},
      {"id": "2026-11", "type": "month", "label": "2026-11 (até 16/11)", "partial": true},
      {"id": "S46", "type": "week", "label": "S46 · 09/11 a 15/11"}
    ]
  },
  "shops": [
    {"shop_id": "5764608...", "shop_name": "...", "group_name": "...", "brand_name": "...", "tier": 1,
     "city_name": "...", "county_name": "...", "manager": "...", "bd": "...", "culinary": "...",
     "is_open": 1, "is_didi_sign": 1, "is_didi_rtbo": 1, "is_suspend": 0, "is_effective_online": 1}
  ],
  "facts": {                                  // arrays paralelos; 1 posição = (loja, período)
    "shop": [], "period": [],                 // índices em shops e meta.periods
    "orders": [], "gmv": [], "cancel_bduty": [], "bad_review": [],
    "rel_num": [], "rel_den": [],             // reliability: numerador e denominador
    "promo_orders": [], "eff": []             // eff = 1 se is_effective_online no período
  }
}
```

### Pseudo-SQL
```sql
-- shops (Database)
SELECT shop_id, shop_name, grupo AS group_name, brand_name, tier, city_name, county_name, manager,
       bd_user_name AS bd, main_category_opencheck AS culinary,
       is_open, is_didi_sign, is_didi_rtbo, is_suspend, is_effective_online
FROM ka_controle_interno WHERE date_ref = :ultimo_dia;

-- facts por mês (repetir com date_trunc('week') para as 8 semanas fechadas)
SELECT shop_id, date_trunc('month', date_ref) AS periodo,
       SUM(complete_orders) AS orders, SUM(gmv) AS gmv,
       SUM(cancelled_orders_bduty) AS cancel_bduty, SUM(bad_rating_order_cnt_b) AS bad_review,
       SUM(real_open_mins) AS rel_num, SUM(set_duration_mins) AS rel_den,   -- versão "Reliability On." a confirmar
       SUM(special_dish_ord_num) AS promo_orders,                            -- ou o campo de "Promo orders" do Data E
       MAX(is_effective_online) AS eff
FROM ka_controle_interno
WHERE date_ref BETWEEN :inicio AND :ultimo_dia
GROUP BY 1,2;
```

### Tamanho e checagens
- ~25 mil lojas × 11 períodos × 8 métricas ≈ 2,2 milhões de números (≈ 9–10 MB). Se ficar pesado, reduzir para 2 meses + 4 semanas.
- Total de Complete orders do período = mesma soma no Data E com os filtros padrão (is_open = 1, is_didi_sign = 1, is_suspend = 0).
- Promo coverage do Playbook = promo orders ÷ complete orders, conferir 2–3 linhas contra a visão atual.
