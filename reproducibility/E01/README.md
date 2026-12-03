# E01 — Registro científico definitivo da otimização dos hiperparâmetros

**Data da consolidação científica: 3 de dezembro de 2026.**

Commit de referência: `7c766633400609204ad7e33e5e615339b5fb767b`. A E01H.1 registrou a investigação das quatro estratégias; a presente síntese acrescenta a seleção unificada, sua avaliação e integração ao tutorial. O registro histórico completo é preservado no ativo `E01_scientific_record.zip` da versão E01. Seus resultados históricos não devem ser confundidos com os resultados definitivos do tutorial.

## Delineamento e custo computacional

Foram preservados indivíduos, marcadores, cenários/traits, partições e sementes. A avaliação usa 5 repetições × 5 folds externos e 4 folds internos; 150 tarefas simuladas e 75 reais. O RMSE interno na escala original é o critério primário, seguido de Pearson interno, número de parâmetros, soma das penalizações, taxa de aprendizado e TieBreakID universal. A avaliação externa não seleciona configurações.

| Estratégia histórica | Candidatos por tarefa | Novos ajustes internos |
|:--|--:|--:|
| T0 (sequencial) | 70 | 63.000 |
| T1a (conjunta, domínio original) | 70 | 29.760 |
| T1b (conjunta ampliada) | 180 | 96.240 |
| T2 (conjunta refinada) | 180 | 134.144 |
| Total | 500 associações | 323.144 |

Das 450.000 associações de ajustes internos, 126.856 foram reutilizadas por identidade exata. Os 2.929 ajustes finais únicos exigiram 5.858 treinamentos (seleção de épocas e refit). Total: 329.002 treinamentos, contra 457.200 nominais, excluindo 176 testes funcionais da E01B. A união não é uma grade fatorial completa.

## Quatro hipóteses experimentais

A tabela registra as três variantes regularizadas; as diferenças de Pearson e ganhos percentuais de RMSE são médias pareadas por tarefa, variante e alvo. Ganho positivo favorece a alternativa. Nos simulados, o alvo interno é fenotípico mesmo quando o alvo externo é genético. Não há testes de significância nem interpretação causal de domínio ou penalização.

| Hipótese | Alternativa / referência | Alvo externo | N Pearson externo | Δr interno | Δr externo | Ganho RMSE interno (%) | Ganho RMSE externo (%) |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| H01 | T1a / T0 | Genetic | 450 | -0.01026 | -0.02412 | -1.310 | -10.826 |
| H01 | T1a / T0 | Phenotype | 450 | -0.01026 | -0.01786 | -1.310 | -2.705 |
| H01 | T1a / T0 | BLUP | 225 | -0.02940 | 0.00757 | -1.957 | 0.103 |
| H02 | T2 / T1b | Genetic | 450 | -0.00174 | 0.00068 | 0.014 | 1.160 |
| H02 | T2 / T1b | Phenotype | 450 | -0.00174 | 0.00091 | 0.014 | 0.324 |
| H02 | T2 / T1b | BLUP | 224 | -0.00124 | -0.00163 | -0.050 | -0.227 |
| H03 | T1b / T1a | Genetic | 450 | 0.01731 | 0.02184 | 2.003 | 5.559 |
| H03 | T1b / T1a | Phenotype | 450 | 0.01731 | 0.01509 | 2.003 | 1.867 |
| H03 | T1b / T1a | BLUP | 224 | 0.02958 | -0.00000 | 1.970 | 0.232 |
| H04 | T2 / T0 | Genetic | 450 | 0.00531 | -0.00160 | 0.763 | -1.115 |
| H04 | T2 / T0 | Phenotype | 450 | 0.00531 | -0.00186 | 0.763 | -0.205 |
| H04 | T2 / T0 | BLUP | 225 | -0.00107 | 0.00394 | 0.054 | 0.626 |
| Complementar | T1b / T0 | Genetic | 450 | 0.00705 | -0.00228 | 0.745 | -2.671 |
| Complementar | T1b / T0 | Phenotype | 450 | 0.00705 | -0.00277 | 0.745 | -0.580 |
| Complementar | T1b / T0 | BLUP | 224 | 0.00017 | 0.00605 | 0.098 | 0.613 |

H01: a busca conjunta restrita não trouxe vantagem generalizada. H02: o refinamento teve ganhos externos pequenos nos simulados e não universais; T1b e T2 não são aninhados. H03: a ampliação recuperou parte substancial das perdas de T1a nos simulados, com melhora interna e resposta externa dependente dos dados. H04: ganhos específicos, sobretudo reais, não demonstraram superioridade universal sobre T0.

## Tuning definitivo

A união das quatro estratégias contém 80.786 pares tarefa–configuração únicos e 323.144 avaliações internas (53.866/215.464 simuladas; 26.920/107.680 reais). A seleção de 900 configurações (600 simuladas, 300 reais) foi congelada antes da recuperação das predições; todos os refits existiam. SHA-256: `6753d5f85143767a28df18ed0dd19cd36a09a2f10d33658b24fdda68cda7857a`. Não houve treinamento adicional na E01H.

Foram recuperadas 120.000 predições simuladas e 11.700 reais, com 1.500 avaliações ANN e 1.125 GBLUP (2.625 no total). As 1.500 avaliações ANN possuem todas as seis métricas finitas. Quatro avaliações GBLUP reais LP têm correlações e slope indefinidos e são mantidas nos erros.

### Contrastes externos do unificado com as estratégias históricas

Apenas variantes regularizadas. N é a quantidade de diferenças finitas; ganho RMSE é a média de `100*(RMSE_ref-RMSE_alt)/RMSE_ref`.

| Referência | Alvo | N Pearson | N RMSE | Δ Pearson | Ganho RMSE (%) |
| :-- | :-- | :-- | :-- | :-- | :-- |
| T0 | Genetic | 450 | 450 | -0.00040 | -1.678 |
| T0 | Phenotype | 450 | 450 | -0.00057 | -0.251 |
| T0 | BLUP | 225 | 225 | +0.01005 | +1.042 |
| T1a | Genetic | 450 | 450 | +0.02373 | +6.445 |
| T1a | Phenotype | 450 | 450 | +0.01729 | +2.165 |
| T1a | BLUP | 225 | 225 | +0.00248 | +0.582 |
| T1b | Genetic | 450 | 450 | +0.00188 | +0.693 |
| T1b | Phenotype | 450 | 450 | +0.00220 | +0.292 |
| T1b | BLUP | 224 | 225 | +0.00450 | +0.240 |
| T2 | Genetic | 450 | 450 | +0.00120 | -0.878 |
| T2 | Phenotype | 450 | 450 | +0.00129 | -0.066 |
| T2 | BLUP | 225 | 225 | +0.00611 | +0.246 |

O unificado melhora as médias pareadas dos reais frente às quatro estratégias, mas não garante ganho externo nos simulados. Não se modificou a seleção em resposta a esses resultados.

### Principais resultados científicos

#### Dados genômicos simulados

Os GBLUPs lideram as quatro métricas principais em relação aos valores genéticos verdadeiros em cada cenário. A tabela apresenta o maior Pearson médio entre ANNs e GBLUPs e os modelos líderes nas demais métricas. Todas as médias utilizam os 25 folds externos.

| Cenário | Maior Pearson ANN | Maior Pearson GBLUP | Maior Spearman | Menor RMSE | Menor MAE |
| :-- | :-- | :-- | :-- | :-- | :-- |
| C1 | ANN-L1+L2; 0.7029 | GBLUP-ADE; 0.7324 | GBLUP-ADE | GBLUP-ADE | GBLUP-ADE |
| C2 | ANN-0; 0.7450 | GBLUP-ADE; 0.7704 | GBLUP-ADE | GBLUP-ADE | GBLUP-ADE |
| C3 | ANN-L1; 0.8009 | GBLUP-AD; 0.8129 | GBLUP-AD | GBLUP-AD | GBLUP-ADE |
| C4 | ANN-L2; 0.8409 | GBLUP-AD; 0.8595 | GBLUP-AD | GBLUP-AD | GBLUP-AD |
| C5 | ANN-0; 0.8540 | GBLUP-AD; 0.8695 | GBLUP-AD | GBLUP-AD | GBLUP-AD |
| C6 | ANN-0; 0.8981 | GBLUP-AD; 0.9141 | GBLUP-AD | GBLUP-AD | GBLUP-AD |

Para o alvo fenotípico complementar, a ANN-L2 apresenta o maior Spearman médio em C3 (0,582280 contra 0,582120 do GBLUP-AD). A diferença é pequena e descritiva. Recuperação do sinal genético e predição fenotípica são objetivos distintos. O número de QTL e a herdabilidade nominal variam conjuntamente; não se isolam seus efeitos nem se agregam erros brutos entre cenários.

#### Dados reais de Coffea arabica

O GBLUP-A lidera Pearson e Spearman médios nos folds externos finitos comuns e RMSE médio nas três características. A ANN-L1 apresenta o menor MAE em LP. A tabela apresenta os líderes descritivos, com contagens de correlações separadas dos 25 folds utilizados para erros. Predições constantes permanecem na avaliação dos erros.

| Característica | Folds comuns | Pearson | Spearman | RMSE | MAE |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Cer | 25 | GBLUP-A; 0.6303 | GBLUP-A; 0.6297 | GBLUP-A; 0.1615 | GBLUP-A; 0.1306 |
| BM | 25 | GBLUP-A; 0.3062 | GBLUP-A; 0.2607 | GBLUP-A; 0.1445 | GBLUP-AD; 0.1190 |
| LP | 23 | GBLUP-A; 0.2073 | GBLUP-A; 0.2137 | GBLUP-A; 1.2385 | ANN-L1; 0.9678 |

Todos os 12 pares ANN–GBLUP favorecem GBLUP em cada métrica principal para Cer e BM. Em LP, 4 contrastes médios de Pearson, 3 de Spearman e 6 de MAE favorecem ANN; nenhum contraste de RMSE favorece ANN. Os conjuntos finitos pareados podem diferir do conjunto comum aos sete modelos. Os erros brutos são específicos de cada característica.

| Característica | Spearman global | Menor erro médio de classificação | Recuperação dos 20% superiores |
| :-- | :-- | :-- | :-- |
| Cer | GBLUP-A; 0.6425 | GBLUP-A; 36.40 | ANN-L1; 23/39 |
| BM | ANN-0; 0.2703 | ANN-0; 53.84 | GBLUP-A; 11/39 |
| LP | ANN-L1+L2; 0.2446 | ANN-L1; 53.71 | ANN-L2; 14/39 |

A classificação OOF e a recuperação do grupo superior avaliam a ordenação individual após a média das cinco predições, não a associação média dentro dos folds. A ANN-L1 recupera 23 dos 39 maiores BLUPs de Cer, contra 22 de cada GBLUP. O kappa ponderado varia de 0,7885 a 1,0000 (Cer), 0,6667 a 0,9615 (BM) e 0,4359 a 0,9872 (LP). GBLUP-AD e GBLUP-ADE apresentam a maior concordância. A concordância avalia estratos preditos, não validade preditiva ou ganho de seleção realizado.

#### Regularização explícita dos pesos

Os seguintes líderes entre variantes ANN são descritivos, não regras de seleção de modelos.

| Critério | Cer | BM | LP |
| :-- | :-- | :-- | :-- |
| Pearson médio (folds comuns) | ANN-L1+L2 | ANN-L1+L2 | ANN-L1+L2 |
| Spearman médio (folds comuns) | ANN-L1+L2 | ANN-0 | ANN-L1+L2 |
| RMSE médio | ANN-L1+L2 | ANN-L2 | ANN-L1 |
| MAE médio | ANN-L1+L2 | ANN-L2 | ANN-L1 |
| Spearman global | ANN-L1+L2 | ANN-0 | ANN-L1+L2 |
| Erro absoluto médio de classificação | ANN-L1 | ANN-0 | ANN-L1 |
| Recuperação do grupo superior | ANN-L1 | ANN-0, ANN-L2 | ANN-L2 |

O benefício mais evidente da regularização para Pearson dos valores genéticos ocorre em C1. Nos dados reais, a ANN-L1+L2 lidera Pearson médio entre ANNs nas três características, mas os erros e as classificações mais favoráveis dependem da característica. Viés e inclinação complementam a calibração; uma inclinação média próxima de um não garante boa calibração em cada fold. Arquitetura, taxa de aprendizado e penalizações aplicáveis são selecionadas independentemente para cada variante; as comparações não identificam efeitos causais isolados das penalizações.

#### Conclusões científicas integradas

A busca unificada amplia a cobertura de candidatos, mas não garante melhor desempenho externo. Os GBLUPs permanecem como referência descritiva mais favorável na recuperação do sinal genético e na associação nos folds comuns e RMSE dos dados reais. Benefícios específicos das ANNs ocorrem em Spearman fenotípico em C3, MAE em LP e em critérios de classificação ou recuperação do grupo superior nos dados reais. O domínio ampliado foi desenvolvido retrospectivamente com os mesmos dados e partições: embora cada seleção definitiva utilize apenas RMSE interno e critérios de desempate, os resultados não constituem uma validação externa independente do processo de desenvolvimento. Os folds repetidos são dependentes e os BLUPs reais foram estimados antes da validação genômica. As comparações não estabelecem superioridade universal, significância ou ganho genético realizado. Consulte [M05](../../analysis/simulated_data_comparison.Rmd) e [R05](../../analysis/real_data_comparison.Rmd).

## Rastreabilidade e distribuição

As seis páginas analíticas ANN/tuning/comparação foram aprovadas antes da consolidação documental. A versão E01 preserva os Rmds, figuras e resultados numéricos; as páginas antigas recebem exclusivamente os novos itens de navegação. O pacote das 15 dependências preserva caminhos e hashes ([manifesto](publication_dependencies.csv)); os resultados finais e as tabelas de comparação permanecem nos caminhos canônicos. Veja a [versão E01](https://github.com/WevertonGomesCosta/Genomic-Prediction-using-Regularized-Artificial-Neural-Networks/releases/tag/e01-unified-ann) e o [README](../../README.md).

O registro completo E01H.1 (hipóteses, 20 tabelas e 12 figuras selecionadas) é mantido como documento histórico na versão, com as tabelas finais complementares. A reprodução de renderizações e avaliações não exige retreinamento. Os chunks demonstram ajustes individuais, não constituem reconstrução automatizada integral da investigação histórica. Os arquivos experimentais integrais e checkpoints permanecem em arquivo local.

O desenvolvimento do espaço de busca foi retrospectivo; não há validação externa independente do desenvolvimento, os folds são dependentes e os BLUPs reais precedem a validação genômica. Não se autoriza uma segunda fase de otimização por este registro.
