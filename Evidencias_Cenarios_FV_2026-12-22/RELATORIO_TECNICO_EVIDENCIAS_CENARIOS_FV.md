# RELATÓRIO TÉCNICO DE EVIDÊNCIAS

## Simulação de cenários fotovoltaicos, armazenamento e operação ilhada

**CEHTES**  
**Data:** 22 de dezembro de 2026  
**Versão:** 1.0  
**Projeto de simulação:** `D:\microrredes\ProjetoPowerFlow`

---

## 1. Objetivo

Este relatório registra os seis cenários avaliados para geração fotovoltaica (FV), bateria (BESS), carga, ilhamento e geração a diesel, além de um caso comparativo sem corte prévio de carga. Reúne os resultados principais das simulações transitórias e de regime permanente disponíveis, a análise econômica mensal dos casos conectados à rede e o procedimento para reproduzir as execuções.

O conjunto inclui três variações para avaliar a continuidade durante uma perda de rede: (i) FV conectada à rede com desligamento anti-ilhamento; (ii) arranjo FV operando como fonte formadora de rede e mantendo toda a carga modelada; e (iii) corte prévio da parcela não prioritária para manter as cargas prioritárias durante o ilhamento.

## 2. Síntese dos resultados

- Os seis cenários originais e o caso comparativo sem corte têm resultados transitórios de seis segundos, calculados com passo de 0,01 s (600 passos), pelo modelo transitório reduzido de primeira ordem do projeto.
- O cenário 3 representa FV seguidora de rede. Após a perda da rede, a proteção desliga a FV: o modelo registra déficit máximo de 8 kW e energia não suprida de 0,00888 kWh. Esse caso não mantém a carga ilhada.
- O cenário 5 mantém a carga total de 8 kW por quatro segundos no período ilhado simulado, com tensão em 1 pu e frequência em 60 Hz. A simulação pressupõe inversor formador de rede e disponibilidade FV constante durante o intervalo.
- O cenário 6 corta 7 kW de carga não prioritária antes da abertura da rede. Os 8 kW de cargas prioritárias permanecem atendidos pelos mesmos quatro segundos simulados, com tensão em 1 pu e frequência em 60 Hz.
- O cenário 7 repete as condições do cenário 6 sem executar o corte: a carga total é 15 kW para 11,907 kW de FV AC. O modelo registra déficit máximo de 3,093 kW, energia não suprida de 0,00343 kWh e não sustenta tensão/frequência na ilha. A comparação visual aparece com o cenário 6 logo acima.
- No transitório do cenário 4 não houve déficit de energia, mas a contingência de curto-circuito trifásico produziu tensão mínima de 0,12 pu e frequência entre 59,13 e 61,62 Hz. O resultado pede revisão dos controles e da proteção antes de qualquer conclusão de desempenho operacional.
- No balanço de 24 horas, o cenário 2 reduziu a importação em relação ao cenário 1 em 14,95 kWh, enquanto deslocou energia por meio da bateria. Na estimativa tarifária de janeiro de 2026, o cenário 2 apresentou maior economia do que o cenário 1 nas duas modalidades tarifárias avaliadas.

## 3. Casos avaliados

| Cenário | Configuração | Evento ou estratégia | Arquivo de entrada |
|---|---|---|---|
| 1 | FV + carga, conectado à rede | Operação de referência sem BESS | `Entradas/cenario_01_fv_carga.json` |
| 2 | FV + BESS + carga, conectado à rede | Carga preferencial da bateria no período solar; sem carga pela rede na ponta | `Entradas/cenario_02_fv_bess_carga.json` |
| 3 | FV + carga, tentativa de ilhamento | FV seguidora de rede desliga quando a rede é perdida | `Entradas/cenario_03_fv_ilhamento.json` |
| 4 | FV + BESS + carga + diesel, ilhado | Diesel e bateria apoiam a microrrede; inclui contingência de curto trifásico no transitório | `Entradas/cenario_04_fv_bess_carga_diesel.json` |
| 5 | FV + carga mantida, ilhado | Inversor FV formador de rede mantém a carga completa | `Entradas/cenario_05_fv_ilha_mantida.json` |
| 6 | FV + carga prioritária, ilhado | Corte prévio da carga não prioritária, depois abertura da rede | `Entradas/cenario_06_fv_corte_previo_cargas_prioritarias.json` |
| 7 | FV + 15 kW de carga, ilhado sem corte | Contrafactual do cenário 6: mesmas cargas e FV, mas sem o evento de corte | `Entradas/cenario_07_fv_ilhamento_sem_corte.json` |

## 4. Método e limites de interpretação

### 4.1 Simulação transitória

Cada arquivo de entrada foi executado pelo comando `transitorio-bess-fv` ou `transitorio-ilhamento-fv`, conforme a configuração. As séries têm seis segundos de duração e passo de 10 ms. Os arquivos JSON de saída preservam as séries temporais usadas nos gráficos.

O modelo transitório do projeto é reduzido e de primeira ordem. Portanto, os gráficos apoiam a comparação dos cenários e a avaliação preliminar de resposta, mas não substituem uma simulação eletromagnética detalhada (EMT), estudos de coordenação de proteção ou ensaios de campo. Os resultados dos cenários 5, 6 e 7 cobrem somente o período simulado de quatro segundos após o ilhamento; não demonstram autonomia prolongada, operação noturna ou desempenho sob variação de irradiância. No cenário 7, o déficit é agregado: sem o comando de corte, o modelo não decide automaticamente qual equipamento ou circuito deixaria de ser atendido.

### 4.2 Regime permanente

Foram calculados balanços horários de 24 horas para os cenários 1, 2 e 4. Há também uma execução de 48 horas do cenário 2 para observar o despacho da bateria ao longo de dois dias. Os indicadores abaixo são somas e extremos registrados nas saídas JSON do projeto.

### 4.3 Análise econômica

A comparação mensal cobre janeiro de 2026, com 744 intervalos horários, para os cenários conectados à rede 1 e 2. A referência tarifária da execução é Equatorial GO, grupo A4, fonte ANEEL_CKAN, data de referência 31/01/2026. A alíquota de ICMS de 19% é um parâmetro de estimativa usado pelo modelo. A análise não contabiliza créditos do SCEE, CAPEX, OPEX, encargos fixos ou calendário de feriados. Os valores servem à comparação dos casos dentro dessas premissas e não são uma fatura ou proposta comercial.

## 5. Resultados transitórios

| Cenário | Resultado principal | Indicadores registrados |
|---|---|---|
| 1 | Operação conectada estável na janela simulada | Importação acumulada 0,11088 kWh; tensão de 0,98983 a 1,000 pu; potência residual máxima 7,53 kW |
| 2 | BESS reduz a importação transitória e participa do balanço | Importação 0,04500 kWh; tensão mínima 0,99583 pu; SOC de 70,00% para 69,93% |
| 3 | FV desliga após a perda de rede; cargas não são sustentadas | Déficit máximo 8,00 kW; energia não suprida 0,00888 kWh; tempo de suporte 0 s |
| 4 | Diesel e BESS mantêm o balanço de energia, com excursão acentuada durante o curto | Déficit 0 kWh; diesel 0,22647 kWh e potência máxima 150,47 kW; tensão mínima 0,12 pu; frequência 59,13–61,62 Hz; corrente de curto máxima 2.245,57 A |
| 5 | FV formadora de rede mantém a carga ilhada completa na janela modelada | Déficit 0 kWh; suporte 4,0 s; tensão 1,00 pu; frequência 60,00 Hz |
| 6 | Corte da carga não prioritária antes do ilhamento mantém 8 kW prioritários | Corte de 7 kW a 1,5 s; ilhamento a 2,0 s; déficit 0 kWh; suporte 4,0 s; tensão 1,00 pu; frequência 60,00 Hz |
| 7 | Sem corte, a FV não cobre os 15 kW de carga agregada | FV 11,907 kW; déficit máximo 3,093 kW e energia não suprida 0,00343 kWh; suporte 0 s; tensão mínima ≈0 pu e frequência mínima ≈0 Hz |

Os valores de energia de seis segundos são específicos à janela transitória e não devem ser comparados diretamente aos totais de 24 horas ou mensais. No cenário 4, a energia de diesel de 0,22647 kWh também é uma grandeza da janela transitória, distinta do balanço de 24 horas.

### 5.1 Potência e balanço nos seis casos

![Potências e balanço de potência dos seis cenários durante a simulação transitória.](graficos/transitorios_potencia_01_a_06.png){width=6.2in}

### 5.2 Tensão e frequência

![Resposta de tensão e frequência nos cenários transitórios.](graficos/transitorios_tensao_frequencia_01_a_06.png){width=6.2in}

### 5.3 Comparação direta: cenário 6 com corte e cenário 7 sem corte

Os dois painéis estão empilhados para manter iguais as condições iniciais: carga total de 15 kW, potência FV disponível de 11,907 kW AC, inversor formador de rede e abertura da rede em 2,0 s. No painel superior, o corte de 7 kW ocorre em 1,5 s e a ilha mantém os 8 kW prioritários. No painel inferior, a carga permanece em 15 kW: após a abertura da rede, o modelo registra déficit de até 3,093 kW e não mantém tensão e frequência.

![Comparação empilhada do cenário 6 com corte prévio e do cenário 7 sem corte de carga.](graficos/comparacao_cenario_06_corte_vs_07_sem_corte.png){width=6.2in}

## 6. Resultados de regime permanente

| Indicador, janela de 24 h | Cenário 1: FV + carga | Cenário 2: FV + BESS + carga | Cenário 4: FV + BESS + carga + diesel |
|---|---:|---:|---:|
| Intervalos convergidos | 24/24 | 24/24 | 24/24 |
| Energia da carga | 1.942,80 kWh | 1.942,80 kWh | 1.942,80 kWh |
| Energia FV | 90,44 kWh | 90,44 kWh | 90,44 kWh |
| Energia importada da rede | 1.852,36 kWh | 1.837,41 kWh | — (ilhado) |
| Carga da bateria | — | 61,05 kWh | — |
| Descarga da bateria | — | 76,00 kWh | 57,00 kWh |
| Energia diesel | — | — | 1.795,36 kWh |
| SOC inicial → final | — | 70% → 48% | 70% → 10% |
| Tensão mínima–máxima | 0,9814–0,9933 pu | 0,9833–0,9933 pu | 0,9839–0,9933 pu |
| Maior importação da rede | 114,00 kW | 105,10 kW | — |

No período de 48 horas do cenário 2, o despacho reforça a preferência por excedente FV e carga da bateria durante a janela solar. A regra configurada proíbe carga pela rede entre 18 h e 21 h; fora da janela solar, o carregamento de contingência da rede só ocorre quando o SOC está no mínimo. A descarga é programada entre 18 h e 23 h.

![Despacho da bateria nas primeiras 48 horas do cenário 2.](graficos/despacho_bess_primeiras_48h.png){width=6.2in}

## 7. Análise econômica dos casos conectados à rede

Os custos abaixo comparam o cenário sem FV/BESS de referência, o cenário 1 e o cenário 2 no mesmo mês e sob os mesmos parâmetros tarifários. A coluna “economia” é a diferença para a referência sem FV/BESS.

### Tarifa Azul — janeiro de 2026

| Caso | Custo estimado | Economia ante a referência |
|---|---:|---:|
| Referência sem FV/BESS | R$ 34.823,11 | — |
| Cenário 1: FV + carga | R$ 33.426,70 | R$ 1.396,40 |
| Cenário 2: FV + BESS + carga | R$ 32.686,09 | R$ 2.137,01 |

### Tarifa Verde — janeiro de 2026

| Caso | Custo estimado | Economia ante a referência |
|---|---:|---:|
| Referência sem FV/BESS | R$ 40.911,18 | — |
| Cenário 1: FV + carga | R$ 39.751,63 | R$ 1.159,55 |
| Cenário 2: FV + BESS + carga | R$ 36.625,85 | R$ 4.285,33 |

No balanço mensal, o cenário 1 importa 53.686,23 kWh. O cenário 2 importa 53.917,60 kWh, carrega 2.587,37 kWh e descarrega 2.356,00 kWh. A importação total do cenário 2 é 231,37 kWh maior, mas o deslocamento de consumo entre períodos tarifários reduz o custo estimado nos parâmetros desta execução. Isso evidencia o efeito do perfil tarifário e das perdas/ciclos de armazenamento; não significa que a BESS reduza a energia total importada neste mês.

![Comparativo econômico mensal dos casos conectados à rede.](graficos/economia_janeiro_2026.png){width=6.2in}

## 8. Procedimento para gerar os cenários

### 8.1 Preparar o ambiente

1. Abrir PowerShell e entrar na pasta do projeto:

   ```powershell
   Set-Location 'D:\microrredes\ProjetoPowerFlow'
   ```

2. Usar o ambiente virtual Python 3.13 já preparado no projeto e declarar um atalho para a CLI. A inicialização de `sitecustomize` faz parte da forma de execução validada neste ambiente:

   ```powershell
   $python = '.\.venv313\Scripts\python.exe'
   $cli = 'import sitecustomize; from microrredes.cli import main; raise SystemExit(main())'
   function Invoke-Microrredes {
       & $python -X utf8 -c $cli @args
       if ($LASTEXITCODE -ne 0) { throw "A CLI terminou com código $LASTEXITCODE" }
   }
   ```

3. Confirmar que as entradas dos cenários originais estão disponíveis:

   ```powershell
   Get-ChildItem .\Entradas\cenario_0*.json
   ```

### 8.2 Rodar as seis simulações transitórias originais

Execute os comandos abaixo na pasta do projeto. Eles selecionam o modelo adequado e gravam um JSON por cenário em `resultados`.

```powershell
Invoke-Microrredes transitorio-bess-fv --entrada Entradas/cenario_01_fv_carga.json --saida resultados/transitorio_cenario_01.json
Invoke-Microrredes transitorio-bess-fv --entrada Entradas/cenario_02_fv_bess_carga.json --saida resultados/transitorio_cenario_02.json
Invoke-Microrredes transitorio-ilhamento-fv --entrada Entradas/cenario_03_fv_ilhamento.json --saida resultados/transitorio_cenario_03.json
Invoke-Microrredes transitorio-bess-fv --entrada Entradas/cenario_04_fv_bess_carga_diesel.json --saida resultados/transitorio_cenario_04.json
Invoke-Microrredes transitorio-ilhamento-fv --entrada Entradas/cenario_05_fv_ilha_mantida.json --saida resultados/transitorio_cenario_05.json
Invoke-Microrredes transitorio-ilhamento-fv --entrada Entradas/cenario_06_fv_corte_previo_cargas_prioritarias.json --saida resultados/transitorio_cenario_06.json
```

Para produzir o contrafactual sem corte (cenário 7), use o JSON incluído na pasta de evidências e grave a saída no mesmo pacote:

```powershell
Invoke-Microrredes transitorio-ilhamento-fv --entrada 'D:\microrredes\CEHTES_SEMA\Evidencias_Cenarios_FV_2026-12-22\Entradas\cenario_07_fv_ilhamento_sem_corte.json' --saida 'D:\microrredes\CEHTES_SEMA\Evidencias_Cenarios_FV_2026-12-22\resultados\transitorio_cenario_07_sem_corte.json'
```

### 8.3 Rodar os balanços de 24 horas

```powershell
Invoke-Microrredes regime-permanente --entrada Entradas/cenario_01_fv_carga.json --periodo 24h --tipo-dia util --saida resultados/regime_cenario_01_24h.json
Invoke-Microrredes regime-permanente --entrada Entradas/cenario_02_fv_bess_carga.json --periodo 24h --tipo-dia util --saida resultados/regime_cenario_02_24h.json
Invoke-Microrredes regime-permanente --entrada Entradas/cenario_04_fv_bess_carga_diesel.json --periodo 24h --tipo-dia util --saida resultados/regime_cenario_04_24h.json
```

### 8.4 Gerar a análise econômica mensal dos casos conectados

O comando seguinte é repetido para os cenários 1 e 2. No trecho de exemplo, o cenário 1 é executado; troque o arquivo de entrada e de saída para produzir o cenário 2.

```powershell
Invoke-Microrredes regime-permanente --entrada Entradas/cenario_01_fv_carga.json --periodo ano --ano 2026 --horas 744 --economia-rede --referencia-tarifaria 2026-01-31 --distribuidora 'EQUATORIAL GO' --grupo A4 --icms 0.19 --saida resultados/cenario_01_economia_jan2026.json
Invoke-Microrredes regime-permanente --entrada Entradas/cenario_02_fv_bess_carga.json --periodo ano --ano 2026 --horas 744 --economia-rede --referencia-tarifaria 2026-01-31 --distribuidora 'EQUATORIAL GO' --grupo A4 --icms 0.19 --saida resultados/cenario_02_economia_jan2026.json
```

Os resultados mensais consolidados desta entrega estão em `resultados/analise_economica_fv_jan2026.json`.

### 8.5 Conferir os arquivos e gráficos

1. Conferir se os arquivos JSON foram gravados e abrir os resultados que deseja revisar:

   ```powershell
   Get-ChildItem .\resultados\transitorio_cenario_0*.json
   Get-ChildItem .\resultados\regime_cenario_*.json
   Get-Content .\resultados\transitorio_cenario_05.json -TotalCount 30
   ```

2. Os PNGs apresentados neste relatório foram gerados a partir das séries e resumos gravados pelo projeto. Eles acompanham a entrega em `graficos/`. A comparação empilhada dos cenários 6 e 7 pode ser refeita com:

   ```powershell
   & 'D:\microrredes\ProjetoPowerFlow\.venv313\Scripts\python.exe' 'D:\microrredes\CEHTES_SEMA\Evidencias_Cenarios_FV_2026-12-22\gerar_grafico_comparacao_corte.py'
   ```

   Para recompor o PDF com os cinco gráficos PNG do pacote, execute:

   ```powershell
   & 'D:\microrredes\ProjetoPowerFlow\.venv313\Scripts\python.exe' 'D:\microrredes\CEHTES_SEMA\Evidencias_Cenarios_FV_2026-12-22\gerar_pdf_graficos.py'
   ```

   Os demais gráficos usam os JSONs de `resultados` listados na seção 9.

3. Os casos 3, 5 e 6 representam eventos transitórios de ilhamento. Não há balanço de regime permanente de longa duração para FV isolada nos artefatos desta entrega. O cenário 4 é o caso ilhado com balanço de 24 horas.

## 9. Rastreabilidade e evidências anexas

As entradas e saídas originais permanecem no projeto `D:\microrredes\ProjetoPowerFlow`. Esta pasta de entrega inclui cópias dos arquivos de entrada, dos resultados usados e dos gráficos apresentados, para permitir conferência sem alterar o projeto de simulação.

**Entradas:** seis arquivos originais `Entradas/cenario_01` a `cenario_06` e a entrada comparativa `cenario_07_fv_ilhamento_sem_corte.json`.  
**Transitórios:** `resultados/transitorio_cenario_01.json` a `resultados/transitorio_cenario_06.json`, mais `resultados/transitorio_cenario_07_sem_corte.json`.  
**Regime permanente:** `resultados/regime_cenario_01_24h.json`, `regime_cenario_02_24h.json`, `regime_cenario_02_48h.json` e `regime_cenario_04_24h.json`.  
**Economia:** `resultados/analise_economica_fv_jan2026.json`.  
**Gráficos:** potência transitória, tensão/frequência, comparação empilhada com/sem corte, economia de janeiro de 2026 e despacho da BESS em 48 horas.

A fonte tarifária é o conjunto oficial da ANEEL [Tarifas de aplicação das distribuidoras de energia elétrica](https://dadosabertos.aneel.gov.br/pt_BR/dataset/tarifas-distribuidoras-energia-eletrica), que publica tarifas TE e TUSD por distribuidora. Os valores específicos desta análise são os dados e parâmetros registrados no JSON de análise econômica do projeto.

## 10. Verificações executadas

Na preparação dos casos do projeto, foram executados testes focados para ilhamento FV e regime permanente: **16 testes passaram**. Nesta atualização, a entrada comparativa do cenário 7 foi executada pela CLI Python 3.13; os JSONs de entrada e saída foram conferidos. O registro de testes não representa aprovação de todos os testes do repositório nem validação de campo.

## 11. Conclusão técnica

Os resultados sustentam quatro conclusões distintas. A FV seguidora de rede do cenário 3 desliga ao perder a referência da rede e não mantém as cargas. O par empilhado 6–7 evidencia o efeito do corte prévio: com corte de 7 kW, o cenário 6 mantém 8 kW prioritários na janela simulada; sem corte, o cenário 7 conserva o déficit agregado e não sustenta tensão/frequência. O cenário 5 mantém sua carga de 8 kW nas hipóteses simuladas. O cenário 4 fecha o balanço de energia de 24 horas com bateria e diesel, mas sua excursão de tensão e frequência durante o curto trifásico deve ser revisada.

Para os casos conectados, a FV reduz o custo estimado frente à referência sem FV/BESS nas duas tarifas. Sob os parâmetros tarifários usados em janeiro de 2026, a bateria aumenta a economia estimada por deslocar energia entre períodos. A decisão de investimento requer complementar esta evidência com dados de projeto, custos, encargos aplicáveis e validação das premissas operacionais.
