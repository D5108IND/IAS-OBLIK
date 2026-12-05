# Практична робота № 4.3 — Регресія на наборі даних Kaggle

Практична робота з використання методів машинного навчання для прогнозування вартості житлової нерухомості.

## Файли

- [house_prices_regression.ipynb](./house_prices_regression.ipynb) — повний Jupyter Notebook: аналіз даних, попередня обробка, навчання моделей, оцінювання та графіки.
- [train.csv](./train.csv) — навчальний набір даних (1460 рядків, 81 стовпець).
- [requirements.txt](./requirements.txt) — перелік Python-залежностей.

## Джерело даних

**House Prices: Advanced Regression Techniques** — [сторінка набору даних на Kaggle](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data).

Файл `train.csv` уже включено до цієї папки репозиторію, тому окремо завантажувати його для запуску ноутбука не потрібно. У метаданих Kaggle для цього набору даних зазначено ліцензію MIT. Копія навчального CSV взята з публічного дзеркала GitHub: [djeada/Kaggle-House-Prices/data/train.csv](https://github.com/djeada/Kaggle-House-Prices/blob/main/data/train.csv).

## Запуск локально

1. Клонуйте репозиторій:

   ```bash
   git clone https://github.com/D5108IND/IAS-OBLIK.git
   cd IAS-OBLIK/practical_work_4_3
   ```

2. Створіть віртуальне середовище:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\\Scripts\\Activate.ps1
   ```

3. Встановіть залежності:

   ```bash
   pip install -r requirements.txt
   ```

4. Запустіть Jupyter:

   ```bash
   jupyter notebook
   ```

5. Відкрийте `house_prices_regression.ipynb` та виконайте комірки послідовно зверху вниз.

## Методи

У ноутбуці порівнюються Linear Regression, Ridge Regression, Lasso Regression та Decision Tree Regressor.

Метрики оцінювання: R², MSE та RMSE.

> Числові метрики та графіки формуються під час запуску ноутбука, а не задаються наперед.
