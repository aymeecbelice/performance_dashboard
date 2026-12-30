# Teste de capacidade dos HTMLs KA

Teste sintético reproduzível, sem dados da empresa. JSON compacto, UTF-8; gzip simula transferência HTTP. Tempos são medianas de duas execuções locais do Node com GC explícito.

| Página | Lojas | Dimensão | JSON bruto | Gzip | JSON.parse | Conversão Float32 | Heap após parse | RSS adicional pronta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dash principal | 1.000 | 30 dias | 3.17 MB | 1.07 MB | 15 ms | 101 ms | 6.7 MB | 35.3 MB |
| Dash principal | 3.000 | 60 dias | 17.70 MB | 6.36 MB | 137 ms | 542 ms | 37.8 MB | 154.9 MB |
| Dash principal | 5.000 | 60 dias | 29.50 MB | 10.60 MB | 182 ms | 812 ms | 63.0 MB | 263.6 MB |
| Dash principal | 5.000 | 90 dias | 43.16 MB | 15.85 MB | 213 ms | 1159 ms | 92.8 MB | 356.6 MB |
| Agora (D0) | 5.000 | 15 horas hoje | 2.85 MB | 0.39 MB | 24 ms | 0 ms | 7.4 MB | 20.2 MB |
| Agora (D0) | 10.000 | 15 horas hoje | 5.70 MB | 0.77 MB | 52 ms | 0 ms | 14.7 MB | 31.1 MB |
| Agora (D0) | 25.000 | 15 horas hoje | 14.23 MB | 1.92 MB | 136 ms | 0 ms | 36.6 MB | 70.5 MB |
| Agora (D0) | 50.000 | 15 horas hoje | 28.45 MB | 3.84 MB | 229 ms | 0 ms | 73.2 MB | 149.0 MB |
| RTBO (referência) | 5.000 | 1 fotografia | 1.71 MB | 0.08 MB | 28 ms | 0 ms | 3.0 MB | 8.6 MB |
| RTBO (referência) | 10.000 | 1 fotografia | 3.42 MB | 0.16 MB | 30 ms | 0 ms | 5.9 MB | 15.0 MB |
| RTBO (referência) | 25.000 | 1 fotografia | 8.55 MB | 0.40 MB | 95 ms | 0 ms | 14.5 MB | 36.4 MB |
| RTBO (referência) | 50.000 | 1 fotografia | 17.10 MB | 0.80 MB | 141 ms | 0 ms | 29.1 MB | 68.5 MB |
| Self-Service (referência) | 5.000 | 6 períodos | 2.62 MB | 0.41 MB | 22 ms | 0 ms | 4.5 MB | 13.0 MB |
| Self-Service (referência) | 10.000 | 8 períodos | 5.93 MB | 1.03 MB | 85 ms | 0 ms | 10.4 MB | 26.0 MB |
| Self-Service (referência) | 25.000 | 8 períodos | 14.96 MB | 2.56 MB | 166 ms | 0 ms | 26.0 MB | 61.0 MB |
| Self-Service (referência) | 25.000 | 11 períodos | 17.62 MB | 3.37 MB | 101 ms | 0 ms | 31.7 MB | 71.8 MB |

## Interpretação

- O limite operacional adotado é 25 MB de JSON bruto por página; 40 MB é o bloqueio de publicação. Esses limites deixam margem para o HTML, a expansão de strings no navegador e computadores menos potentes.
- A dash principal é o caso crítico: cada loja-dia gera 26 valores e o HTML ainda cria uma segunda cópia em Float32Array durante a inicialização. O orçamento deve ser controlado por bytes, além de loja × dia.
- Agora (D0), RTBO e Self-Service aceitam mais lojas porque carregam bem menos valores por loja. Mesmo assim, tabelas devem continuar paginadas e exportações completas devem ser geradas sob demanda.
- Gzip reduz a transferência, mas não reduz o custo de JSON.parse nem a memória depois que a página abre.

## Regra para produção

O gerador mede o JSON final antes da injeção. Até 25 MB publica; entre 25 e 40 MB publica apenas com aviso explícito; acima de 40 MB falha e exige reduzir período/escopo ou pré-agregar. Para a dash principal, começar com 90 dias e uma gerência por arquivo; publicar Brasil inteiro somente se o payload medido ficar dentro do orçamento.
