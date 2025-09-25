# Sea Level Predictor

Implementação do projeto **Sea Level Predictor** (freeCodeCamp).

## Ficheiros
- `sea_level_predictor.py` – `draw_plot()` lê o CSV, gera *scatter* e duas retas de *best fit* (todo o período e >=2000 até 2050). Inclui auto-download do dataset.
- `main.py` – gera `sea_level_plot.png` e corre testes.
- `test_module.py` – testes básicos.
- `requirements.txt` – dependências.

## Como correr
```bash
pip install -r requirements.txt
python3 main.py
```

Se o ficheiro `epa-sea-level.csv` não existir, o script tenta descarregar automaticamente de mirrors públicos. Sem internet, coloca o dataset na raiz do projeto com esse nome.
