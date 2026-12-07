# Análise de sinais acústicos para classificação de estados de motores

Repositório de pesquisa exploratória sobre classificação de condições de motores a partir de áudio. Compara pipelines clássicas e de aprendizado de máquina, analisa a robustez a ruído e investiga uma feature de rotação inspirada em técnicas de transcrição musical.

## Perguntas investigadas

- Como o protocolo de divisão dos dados afeta a acurácia estimada?
- Como diferentes pipelines respondem a ruídos e variações de gravação?
- Uma estimativa acústica de rotação pode fornecer uma feature compacta e robusta?
- Quais são os limites de generalização entre gravações e motores?

O código organiza extração de características, classificadores, decodificação temporal, métricas, experimentos e análises estatísticas. O estudo utiliza conjuntos públicos IDMT-ISA-ELECTRIC-ENGINE e A2212; consulte `docs/DATASETS.md` para fontes, organização e ressalvas de avaliação.

## Estado dos resultados

Os documentos de artigo neste repositório descrevem uma fase exploratória e resultados de validação. Eles registram limitações importantes, incluindo a associação entre classe e identidade física do motor em parte dos dados, o desempenho inferior de algumas pipelines e o custo embarcado ainda estimado, não medido no hardware. Não interprete as métricas de validação como diagnóstico industrial validado ou como garantia de generalização.

## Estrutura

- `motorsound/`: carregamento de dados, configuração, splits, métricas e execução.
- `pipelines/`: baselines e variantes de análise, incluindo métodos clássicos, redes e variantes inspiradas no Decifraê.
- `experimentos/`: execução e sumarização dos experimentos.
- `artigo-ICIT/`: metodologia, resultados e decisões da fase exploratória.
- `docs/`: notas sobre datasets e pipelines.
- `tests/`: testes do projeto.

## Instalação

```bash
pip install -r requirements.txt
```

Consulte os documentos de contexto, datasets e pipelines para os comandos e protocolos disponíveis. Os resultados devem ser lidos junto com o split, a condição de ruído e as ressalvas metodológicas correspondentes.

## Aplicação potencial

Uma medição acústica simples pode ser investigada como apoio de baixo custo à triagem ou manutenção preventiva. Antes de qualquer uso industrial, seria necessário validar com dados independentes, motores e sessões variados, condições reais de operação e medições no hardware alvo.

## Tecnologias

Python · processamento digital de sinais · Librosa · NumPy · SciPy · scikit-learn · análise estatística
