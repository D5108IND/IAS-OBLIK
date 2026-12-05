# Практична робота № 3 — Аналіз набору даних з Kaggle

## Файли

- [analysis_kaggle_dataset.ipynb](./analysis_kaggle_dataset.ipynb) — виконана практична робота в Jupyter Notebook із кодом, фактичними статистичними результатами та візуалізаціями.
- [RESULTS.md](./RESULTS.md) — короткий звіт із числовими результатами та графіками.
- [train.csv](./train.csv) — використаний набір даних (1460 записів, 81 стовпець).
- [requirements.txt](./requirements.txt) — залежності Python.
- [figures/](./figures/) — графіки у форматі SVG.

## Набір даних

Використано Kaggle **House Prices: Advanced Regression Techniques**:
https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data

Навчальний файл `train.csv` уже розміщено в цій папці. Набір містить характеристики житлової нерухомості та ціну продажу.

## Запуск

У терміналі з кореня репозиторію:

```bash
cd practical_work_3
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Встановіть бібліотеки та запустіть Jupyter:

```bash
pip install -r requirements.txt
jupyter notebook
```

Відкрийте `analysis_kaggle_dataset.ipynb` і запустіть комірки послідовно. Для запуску потрібен файл `train.csv`, який уже міститься в цій папці.

## Виконані етапи

1. Завантаження й огляд даних.
2. Перевірка пропусків і дублікатів.
3. Очищення даних та кодування категоріальних змінних.
4. Описова статистика.
5. Гістограма, boxplot і scatter plot.
6. Кореляційна матриця та аналіз категоріальних ознак.
7. Підсумковий звіт і висновки.
