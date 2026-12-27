# CEO's Request – NYU

## Olist Marketplace | Profitability Optimization

### Executive Summary

This project evaluates the financial impact of removing
underperforming sellers from an e-commerce marketplace
using data-driven profitability analysis.

### Key Results

| KPI | Current | Optimized |
|---|---:|---:|
| Sellers | 3,095 | 2,205 |
| Revenue (BRL) | 2,776,070 | 2,378,113 |
| IT Costs (BRL) | 500,380 | 407,841 |
| Net Profit (BRL) | 877,800 | 1,190,536 |
| Net Profit Margin | 31.62% | 50.06% |

**Projected Net Profit Increase: 35.63%**

**Estimated Additional Profit: BRL 312,736**

### Profit Optimization Visualization

![Profit Optimization](profit_optimization.png)

### Analytical Methodology

- Data preparation and aggregation
- Seller-level profitability analysis
- Customer review cost modeling
- Non-linear IT operational cost modeling
- Cumulative financial analysis
- What-if scenario analysis
- Profit maximization

### Strategic Recommendation

Under the model assumptions, retaining 2,205 sellers
and removing 890 sellers maximizes net profit among
the evaluated scenarios.

A phased implementation is recommended to assess
customer retention, product availability and demand
substitution before large-scale seller removal.

### Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

### Business Concepts

- Revenue vs. Profitability
- Economies of Scale
- Marginal Profit
- Cost Optimization
- Managerial Decision-Making

### Author

Rıza Ersoy

Business Analytics | Financial Analysis | Data Science

---

## Original Workintech Project Brief

🏋️‍♀️ CEO’muzun isteğini cevaplama zamanı!

## Problem

>❓ Olist, aşağıdakilere sahip olduğunu göz önünde bulundurduğunda, kârını artırmak için kaç tane düşük performans gösteren seller’ı sistemden çıkarmalıdır?
> - seller başına aylık bazı revenues
> - order başına bazı revenues
> - kötü review’lar başına (tahmini) bazı reputation costs
> - order item sayısıyla artan fakat lineer olmayan (scale effects) IT system operational costs

<details>
  <summary markdown='span'>💡 Hints</summary>
- Önce her order’ın review cost’unu hesaplayıp, daha sonra bu cost’ları seller bazında toplamayı isteyebilirsiniz.
</details>

## ✏️ Sıra sizde!

👉 **`CEO_request.ipynb` notebook’unu açın ve oradan başlayın.**

- Yeni bir Notebook ile başlayacağız
- Önceki notebook’ları yeniden kullanmayın – onlar yalnızca inceleme amacıyla hazırlanmıştı
- Yeniden kullanılabilir tüm logic’iniz `olist/*.py` script’lerinde kodlanmış durumda
