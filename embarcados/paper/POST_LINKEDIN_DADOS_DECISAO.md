# MotorSound: do áudio à decisão

Este pacote organiza a narrativa técnica em cinco etapas — **áudio do motor → extração de características → avaliação do modelo → alerta interpretável → painel** — e gera três gráficos prontos para compor uma sequência de postagens.

## Arquivos gerados

- `figuras/01-pipeline-dados-decisao.png` — como sinais podem virar uma fila de inspeção para motores, bombas e ventiladores.
- `figuras/02-validacao-por-motor.png` — compara a avaliação por arquivo e por motor em um subconjunto Healthy + Propeller.
- `figuras/03-limites-no-esp32.png` — mostra latência e uso de memória observados no ESP32 específico do experimento.
- `figuras/*.svg` — versões vetoriais escaláveis.
- `figuras/painel-motorsound.html` — painel com as três peças.

## Regenerar

No repositório MotorSound, execute:

```powershell
python embarcados/src/python/gerar_post_linkedin.py
```

O script lê `embarcados/paper/numeros_aud.json` e `embarcados/paper/numeros.json` automaticamente e grava os arquivos em `embarcados/results/linkedin/`. Pode-se mudar os caminhos com `--aud-json`, `--main-json` e `--out-dir`. Os SVGs usam somente a biblioteca padrão; para PNG, instale Pillow (`python -m pip install pillow`).

## O que os dados dizem

No subconjunto comparável de motores A2212 M1–M3, a acurácia balanceada do P11 caiu de 75,3% no holdout por arquivo para 68,5% no holdout por motor. A queda pareada foi de **6,8 pontos percentuais**, com IC 95% de 3,1 a 11,6 p.p., por bootstrap agrupado por gravação. Isso é um sinal de que testar em motores não vistos é importante; não demonstra diagnóstico em operação industrial.

No firmware `p11_c_lowmem`, a janela acústica de 1 s levou aproximadamente 2,65 s para processar na placa ESP32 medida, e o uso reportado foi 96,3% da arena de memória. Esses números descrevem aquela combinação de firmware, placa e configuração, não todos os ESP32. Também não medimos consumo de energia.

## Texto-base para LinkedIn

**Como dados de operação viram indicadores para uma decisão?**

No MotorSound, organizei a análise em uma cadeia: o áudio do motor é transformado em características, o modelo é avaliado em dados separados por motor, o resultado vira um alerta com evidências e limites, e o painel aponta uma próxima etapa possível: priorizar uma inspeção.

Um detalhe muda a interpretação: quando a validação separa motores inteiros, o desempenho do P11 caiu 6,8 pontos percentuais neste subconjunto de bancada. É por isso que uma métrica alta em gravações parecidas não basta para afirmar que o sistema generaliza para outros equipamentos.

Também medi o caminho embarcado: no ESP32 testado, uma janela de 1 segundo levou cerca de 2,65 segundos para processar. Esse indicador ajuda a decidir se é preciso otimizar o algoritmo, escolher outro hardware ou levar o processamento para um gateway.

Em uma aplicação futura, sinais acústicos de motores, bombas ou ventiladores poderiam ajudar a ordenar inspeções em uma fábrica ou propriedade rural. Para chegar lá, ainda é necessário validar com equipamentos, condições de operação e dados independentes do cenário real.

**A ideia central:** um modelo não entrega a decisão sozinho. A decisão depende da qualidade do dado, do desenho da validação, da explicação do alerta e da viabilidade do hardware.

#ManutençãoPreditiva #Indústria #Agronegócio #SistemasEmbarcados #MachineLearning #IoT

