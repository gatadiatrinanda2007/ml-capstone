# Customer Segmentation (Intermediate level)

**Problem (Intermediate list, #3 Clustering):** group mall customers by similar behaviour so that marketing can be targeted.

**Data:** `data/Mall_Customers.csv`, 200 customers with Gender, Age, Annual Income (k$) and Spending Score (1-100). No missing values or duplicates.

**Notebook:** `customer_segmentation.ipynb` (run from this folder).

## Method
1. Explore the data. Income and Spending are uncorrelated (0.01); Age has a moderate negative correlation with Spending (-0.33).
2. Standardise Income and Spending (`StandardScaler`) because clustering is distance-based.
3. Choose k with the elbow method and the silhouette score.
4. Compare three algorithms: K-Means, Hierarchical (Ward) and DBSCAN.
5. Profile the segments and name them.

## Results
| Algorithm | Clusters | Noise points | Silhouette | Davies-Bouldin (lower is better) |
|---|---|---|---|---|
| K-Means | 5 | 0 | 0.555 | 0.572 |
| Hierarchical (Ward) | 5 | 0 | 0.554 | 0.578 |
| DBSCAN | 6 | 23 | 0.558 | 0.511 |

- Both elbow and silhouette point to **k = 5**.
- K-Means and Ward agree on 196 of 200 customers.
- DBSCAN's scores ignore its 23 noise points, so they are not directly comparable. Its grid search was limited to at most 15% noise, because an unconstrained search "wins" by labelling most customers as noise.
- Adding Age as a third feature **lowered** the best silhouette (0.428), so the two-feature model was kept.

## Segments (K-Means, k = 5)
| Segment | Size | Avg income (k$) | Avg spending | Name |
|---|---|---|---|---|
| 1 | 39 | 86.5 | 82.1 | High income, high spend |
| 2 | 22 | 25.7 | 79.4 | Young enthusiastic spenders |
| 0 | 81 | 55.3 | 49.5 | Mainstream |
| 3 | 35 | 88.2 | 17.1 | Wealthy but low spenders (biggest opportunity) |
| 4 | 23 | 26.3 | 20.9 | Low income, low spend |

## Limitations
Only 200 customers and three variables; the spending score is defined by the mall and not explained; clustering has no ground truth, so the value of the segments must be tested with real campaigns.
