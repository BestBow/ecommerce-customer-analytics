import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# ---------------------------
# LOAD DATA
# --------------------------
conn = sqlite3.connect("ecommerce.db")
df = pd.read_sql("SELECT * FROM rfm", conn)
conn.close()

# Drop nulls
df = df.dropna(subset=['customer_id', 'recency', 'frequency', 'monetary'])

features = df[['recency', 'frequency', 'monetary']]

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

inertia = []
silhouette_scores = []
k_range = range(2, 9)

for k in k_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(scaled_features)
    inertia.append(km.inertia_)
    silhouette_scores.append(silhouette_score(scaled_features, km.labels_))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(k_range, inertia, marker='o', color='steelblue')
axes[0].set_title("Elbow Method — Optimal K")
axes[0].set_xlabel("Number of Clusters (K)")
axes[0].set_ylabel("Inertia")

axes[1].plot(k_range, silhouette_scores, marker='o', color='coral')
axes[1].set_title("Silhouette Score — Cluster Quality")
axes[1].set_xlabel("Number of Clusters (K)")
axes[1].set_ylabel("Silhouette Score (higher = better)")

plt.tight_layout()
plt.savefig("elbow_silhouette.png", dpi=150)
plt.show()

OPTIMAL_K = 4

kmeans = KMeans(n_clusters=OPTIMAL_K, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(scaled_features)

# ---------------------------
# CLUSTER SUMMARY TABLE
# ---------------------------
summary = df.groupby('cluster').agg(
    num_customers=('customer_id', 'count'),
    avg_recency=('recency', 'mean'),
    avg_frequency=('frequency', 'mean'),
    avg_monetary=('monetary', 'mean')
).round(2)

# Label clusters based on RFM profile
def label_cluster(row):
    if row['avg_recency'] < 40 and row['avg_frequency'] > 8 and row['avg_monetary'] > 3000:
        return 'High Value'
    elif row['avg_recency'] < 70 and row['avg_frequency'] > 4:
        return 'Loyal'
    elif row['avg_recency'] < 130:
        return 'Potential'
    else:
        return 'At Risk'

summary['segment_label'] = summary.apply(label_cluster, axis=1)

print("\n===== CLUSTER SUMMARY =====")
print(summary.to_string())

# ---------------------------
# VISUALIZATION 1: Cluster Distribution
# ---------------------------
cluster_counts = df['cluster'].value_counts().sort_index()
labels = [summary.loc[i, 'segment_label'] for i in cluster_counts.index]

plt.figure(figsize=(8, 5))
bars = plt.bar(labels, cluster_counts.values, color=['#2ecc71', '#3498db', '#f1c40f', '#e74c3c'])
plt.title("K-Means Customer Segmentation — Cluster Distribution")
plt.xlabel("Segment")
plt.ylabel("Number of Customers")
for bar, val in zip(bars, cluster_counts.values):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10,
             str(val), ha='center', fontsize=10)
plt.tight_layout()
plt.savefig("cluster_distribution.png", dpi=150)
plt.show()

# ---------------------------
# VISUALIZATION 2: Recency vs Monetary (scatter by cluster)
# ---------------------------
colors = ['#2ecc71', '#3498db', '#f1c40f', '#e74c3c']
plt.figure(figsize=(9, 6))
for cluster_id in range(OPTIMAL_K):
    subset = df[df['cluster'] == cluster_id]
    plt.scatter(
        subset['recency'],
        subset['monetary'],
        label=summary.loc[cluster_id, 'segment_label'],
        alpha=0.6,
        s=30,
        color=colors[cluster_id]
    )
plt.title("Recency vs Monetary Value by Cluster")
plt.xlabel("Recency (Days Since Last Purchase)")
plt.ylabel("Monetary Value ($)")
plt.legend()
plt.tight_layout()
plt.savefig("recency_vs_monetary.png", dpi=150)
plt.show()

# ---------------------------
# VISUALIZATION 3: Avg RFM per Cluster (grouped bar)
# ---------------------------
rfm_means = summary[['avg_recency', 'avg_frequency', 'avg_monetary']].copy()
rfm_means.index = summary['segment_label']

rfm_normalized = rfm_means / rfm_means.max()

rfm_normalized.plot(kind='bar', figsize=(10, 6), colormap='Set2')
plt.title("Normalized Avg RFM per Segment (K-Means)")
plt.xlabel("Segment")
plt.ylabel("Normalized Score")
plt.xticks(rotation=15)
plt.legend(['Recency', 'Frequency', 'Monetary'])
plt.tight_layout()
plt.savefig("rfm_per_cluster.png", dpi=150)
plt.show()

print("\nCharts saved: elbow_silhouette.png, cluster_distribution.png, recency_vs_monetary.png, rfm_per_cluster.png")