import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "reports" / "learner_features.csv"
REPORTS_DIR = PROJECT_DIR / "reports"
VISUALS_DIR = PROJECT_DIR / "visuals"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
VISUALS_DIR.mkdir(parents=True, exist_ok=True)
learners = pd.read_csv(DATA_FILE)
numeric_columns = [
    "Age",
    "TransactionCount",
    "TotalAmount",
    "AverageCourseRating"
]
numeric_features = learners[numeric_columns].copy()
scaler = StandardScaler()
scaled_numeric = scaler.fit_transform(numeric_features)
scaled_numeric = pd.DataFrame(
    scaled_numeric,
    columns=numeric_columns,
    index=learners.index
)
category_features = pd.get_dummies(
    learners["MostFrequentCategory"],
    prefix="Category",
    dtype=int
)
features = pd.concat(
    [scaled_numeric, category_features],
    axis=1
)
scores = []
for k in range(2, 7):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    labels = model.fit_predict(features)
    score = silhouette_score(features, labels)
    scores.append({
        "NumberOfClusters": k,
        "SilhouetteScore": score
    })
scores_df = pd.DataFrame(scores)
best_k = int(
    scores_df.loc[
        scores_df["SilhouetteScore"].idxmax(),
        "NumberOfClusters"
    ]
)
final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)
learners["Segment"] = final_model.fit_predict(features)
segments_file = REPORTS_DIR / "learner_segments.csv"
learners.to_csv(segments_file, index=False)
segment_profile = learners.groupby("Segment").agg(
    LearnerCount=("UserID", "count"),
    AverageAge=("Age", "mean"),
    AverageTransactions=("TransactionCount", "mean"),
    AverageRecordedAmount=("TotalAmount", "mean"),
    AverageCourseRating=("AverageCourseRating", "mean")
).round(2)
segment_profile["MostCommonCategory"] = (
    learners.groupby("Segment")["MostFrequentCategory"]
    .agg(lambda values: values.mode().iloc[0])
)
profile_file = REPORTS_DIR / "segment_profile.csv"
segment_profile.to_csv(profile_file)
scores_file = REPORTS_DIR / "clustering_scores.csv"
scores_df.to_csv(scores_file, index=False)
plt.figure(figsize=(8, 5))
plt.plot(
    scores_df["NumberOfClusters"],
    scores_df["SilhouetteScore"],
    marker="o"
)
plt.title("Comparing Learner Clustering Results")
plt.xlabel("Number of Clusters")
plt.ylabel("Silhouette Score")
plt.xticks(range(2, 7))
plt.tight_layout()
plt.savefig(
    VISUALS_DIR / "07_clustering_scores.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
plt.close()
print("STEP 7: LEARNER SEGMENTATION")
print("=" * 40)
print("Number of learners:", len(learners))
print("Selected number of clusters:", best_k)
print("\nClustering comparison:")
print(scores_df.round(3).to_string(index=False))
print("\nLearners in each segment:")
print(
    learners["Segment"]
    .value_counts()
    .sort_index()
    .to_string()
)
print("\nSegment profiles:")
print(segment_profile.to_string())
print("\nSaved learner segments:", segments_file)
print("Saved segment profiles:", profile_file)
print("STEP 7 COMPLETE")