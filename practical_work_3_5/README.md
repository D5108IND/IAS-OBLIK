# Практична робота № 3.5 — військові витрати країн світу

## Файли
- [practice_3_5_military_analysis.ipynb](./practice_3_5_military_analysis.ipynb) — Jupyter Notebook з очищенням, трансформацією, EDA, кореляцією та лінійною регресією.
- [RESULTS.md](./RESULTS.md) — звіт із фактичними описовими показниками, результатами моделі й графіками.
- [military_expenditure.csv](./military_expenditure.csv) — CSV з даними 1970–2020 років.
- [requirements.txt](./requirements.txt) — Python-залежності.
- [figures/](./figures/) — підсумкові SVG-графіки.

## Набір даних
**Kaggle:** Military Expenditure by Country from 1970–2020  
https://www.kaggle.com/datasets/prasertk/military-expenditure-by-country-from-19702020

CSV-копія для відтворення роботи отримана з публічного дзеркала:
https://github.com/Usman-Waqar/project/blob/main/military%20expenditure.csv

У вихідному README цього дзеркала набір прямо атрибутовано зазначеному набору Kaggle. Файл у цій папці має назву `military_expenditure.csv`.

Дані охоплюють 1970–2020 роки. Вони не описують військові витрати після 2020 року.

## Запуск
З кореня репозиторію:

```bash
cd practical_work_3_5
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Встановіть залежності та запустіть Jupyter:

```bash
pip install -r requirements.txt
jupyter notebook
```

Відкрийте `practice_3_5_military_analysis.ipynb` і запустіть комірки послідовно.

## Що виконується
1. Завантаження й первинний огляд CSV.
2. Перевірка пропусків і дублікатів.
3. Фільтрація агрегатів і рядків без цільової змінної.
4. Логарифмування абсолютних витрат, MinMax-нормалізація та One-Hot Encoding.
5. Описова статистика та візуалізація.
6. Кореляційний аналіз.
7. Відтворюваний розподіл 80/20.
8. Linear Regression та оцінка R², MSE, RMSE, MAE.

## Методичне застереження
Розподіл 80/20 є випадковим на рівні рядків. Оскільки країни мають повторні річні спостереження, для прогнозування на нових країнах або майбутніх роках потрібна окрема групова чи часова перевірка.
