## FII Analyzer

### Fundamentos locais

Preencha `data/fundamentos_fii.csv` com os dados do relatório gerencial ou
informe oficial de cada fundo. Os campos são:

- `valor_patrimonial_por_cota`;
- `dividendos_12m` (soma dos dividendos por cota dos últimos 12 meses);
- `data_referencia` (data ou competência da informação).
- `fonte` (URL do documento ou página consultada).

A cotação é consultada na Brapi, enquanto os fundamentos permanecem explícitos
no CSV. Assim, P/VP, DY e desconto/prêmio sempre podem ser conferidos pela
fonte e pela data de referência.
