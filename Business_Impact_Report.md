## Supplier Segmentation Analysis

### Introduction

This report analyzes a supplier segmentation project using K-means clustering, based on four key features: Retail Sales, Retail Transfers, Warehouse Sales, and Recency. The dataset was clustered into five groups (Clusters 0-4), visualized via violin plots, and categorized by supplier behavior. The goal is to optimize supplier management, reduce costs, and enhance supply chain efficiency.

### Cluster Summary

- **Cluster 0 (Strategic High-Value Suppliers, Soft green)**: High medians (\~450 Retail Sales, \~450 Transfers, \~750 Warehouse Sales), low recency (\~40), broad spreads indicating reliable high-volume suppliers.
- **Cluster 1 (At-Risk Medium-Value Suppliers, Orange)**: Moderate medians (\~150 Sales, \~150 Transfers, \~200 Warehouse Sales), high recency (\~180), variable past performance.
- **Cluster 2 (Emerging Low-Value Suppliers, Soft blue/purple)**: Low medians (\~50 Sales, \~20 Transfers, \~100 Warehouse Sales), very low recency (\~30), inconsistent activity.
- **Cluster 3 (Spot-Buy Low-Value Suppliers, Pink)**: Very low medians (\~20 Sales, \~40 Transfers, \~50 Warehouse Sales), extremely low recency (\~10), minimal variability.
- **Cluster 4 (Niche Low-Value Suppliers, Lime green)**: Low medians (\~100 Sales, \~30 Transfers, \~150 Warehouse Sales), low recency (\~20), slight warehouse focus.

### Solutions

Solutions for each clusters:

- **Cluster 0**: Strengthening partnerships could boost sales .
- **Cluster 1**: Re-engagement might recover lost opportunities.
- **Cluster 2**: Nurturing could grow sales .
- **Cluster 3**: Optimizing spot buys could cut costs.
- **Cluster 4**: Targeting niche needs might improve warehouse efficiency.

### Recommendations

- Implement the actions for each cluster to realize  potential benefit.
- Develop a predictive model to classify new suppliers into clusters, using features like sales and recency, to automate segmentation (Upcoming feature).
- Monitor KPIs (e.g., sales growth, cost reduction) quarterly to validate impact.