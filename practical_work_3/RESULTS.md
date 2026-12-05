# Результати практичної роботи № 3
## Аналіз набору даних Kaggle — House Prices

**Джерело:** [Kaggle — House Prices: Advanced Regression Techniques](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data)

### Загальна характеристика
- Записів: **1,460**
- Стовпців: **81**
- Числових ознак: **38**
- Категоріальних ознак: **43**
- Пропуски: **6,965** у **19** стовпцях
- Точні дублікати: **0**
- Після очищення: **0** пропусків та **0** дублікатів

### Описова статистика
| Змінна | Середнє | Медіана | Станд. відхилення | Мінімум | Максимум |
|---|---:|---:|---:|---:|---:|
| SalePrice | 180,921.20 | 163,000.00 | 79,442.50 | 34,900 | 755,000 |
| OverallQual | 6.10 | 6.00 | 1.38 | 1 | 10 |
| GrLivArea | 1,515.46 | 1,464.00 | 525.48 | 334 | 5,642 |
| LotArea | 10,516.83 | 9,478.50 | 9,981.26 | 1,300 | 215,245 |
| YearBuilt | 1,971.27 | 1,973.00 | 30.20 | 1,872 | 2,010 |
| TotalBsmtSF | 1,057.43 | 991.50 | 438.71 | 0 | 6,110 |
| GarageCars | 1.77 | 2.00 | 0.75 | 0 | 4 |
| BedroomAbvGr | 2.87 | 3.00 | 0.82 | 0 | 8 |

### Пропущені значення
| Стовпець | Кількість |
|---|---:|
| PoolQC | 1453 |
| MiscFeature | 1406 |
| Alley | 1369 |
| Fence | 1179 |
| FireplaceQu | 690 |
| LotFrontage | 259 |
| GarageType | 81 |
| GarageYrBlt | 81 |
| GarageFinish | 81 |
| GarageQual | 81 |
| GarageCond | 81 |
| BsmtExposure | 38 |
| BsmtFinType2 | 38 |
| BsmtQual | 37 |
| BsmtCond | 37 |
| BsmtFinType1 | 37 |
| MasVnrType | 8 |
| MasVnrArea | 8 |
| Electrical | 1 |

### Кореляція з SalePrice
| Ознака | Pearson r |
|---|---:|
| OverallQual | 0.791 |
| GrLivArea | 0.709 |
| GarageCars | 0.640 |
| GarageArea | 0.623 |
| TotalBsmtSF | 0.614 |
| 1stFlrSF | 0.606 |
| FullBath | 0.561 |
| TotRmsAbvGrd | 0.534 |
| YearBuilt | 0.523 |
| YearRemodAdd | 0.507 |
| GarageYrBlt | 0.486 |
| MasVnrArea | 0.477 |

### Графіки
![Гістограма ціни продажу](figures/saleprice_histogram.svg)

![Коробкова діаграма ціни](figures/saleprice_boxplot.svg)

![Площа та ціна](figures/grlivarea_vs_saleprice.svg)

![Кореляційна матриця](figures/correlation_heatmap.svg)

### Висновок
Найсильніший лінійний зв'язок із ціною продажу має загальна якість будинку (**OverallQual**, r = 0.791), за нею — житлова площа (**GrLivArea**, r = 0.709). Розподіл ціни має правосторонню асиметрію; за правилом 1,5 IQR визначено **61** потенційних викидів. Ці значення не видалялися автоматично, оскільки можуть бути реальними дорогими об'єктами.

Аналіз показав, що набір даних містить достатньо числових і категоріальних характеристик для повноцінного дослідницького аналізу. Мету практичної роботи досягнуто.
