import os
import pandas as pd
import matplotlib.pyplot as plt

import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

class CustomerSegmentation:

    def __init__(self, data_path="outputs/clean_data"):

        self.data_path = data_path

        self.rfm = pd.read_csv(
            os.path.join(
                self.data_path,
                "rfm_data.csv"
            )
        )

        print("RFM Dataset Loaded Successfully")

    def dataset_info(self):

        print("\nDataset Shape")

        print(self.rfm.shape)

        print("\nFirst Five Rows")

        print(self.rfm.head())

        print("\nColumns")

        print(self.rfm.columns)


    def scale_features(self):

    # Select RFM features
        features = self.rfm[["Recency", "Frequency", "Monetary"]]

    # Create scaler object
        scaler = StandardScaler()

    # Scale the features
        self.scaled_features = scaler.fit_transform(features)

        print("\nFeatures Scaled Successfully")

    # Display first five scaled rows
        print(pd.DataFrame(
            self.scaled_features,
            columns=["Recency", "Frequency", "Monetary"]
        ).head())

    def elbow_method(self):

        wcss = []

    # Try K values from 1 to 10
        for k in range(1, 11):

            model = KMeans(
                n_clusters=k,
                random_state=42,
                n_init=10
            )

            model.fit(self.scaled_features)

            wcss.append(model.inertia_)

    # Create figure
        plt.figure(figsize=(8, 5))

        plt.plot(
            range(1, 11),
            wcss,
            marker="o",
            linewidth=2
        )

        plt.title("Elbow Method for Optimal K", fontsize=16)

        plt.xlabel("Number of Clusters (K)")

        plt.ylabel("WCSS")

        plt.xticks(range(1, 11))

        plt.grid(True)

        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/elbow_method.png",
            dpi=300
        )

        plt.show()

    def train_kmeans(self):

    # Create KMeans model
        self.kmeans = KMeans(
            n_clusters=4,
            random_state=42,
            n_init=10
        )

    # Train model
        self.rfm["Cluster"] = self.kmeans.fit_predict(
            self.scaled_features
        )

        print("\nK-Means Model Trained Successfully")

        print("\nCluster Counts")

        print(self.rfm["Cluster"].value_counts())

    def save_segmented_data(self):

        output_path = os.path.join(
            "outputs",
            "clean_data",
            "segmented_customers.csv"
        )

        self.rfm.to_csv(
            output_path,
            index=False
        )

        print("\nSegmented Customers Saved Successfully")


    def save_model(self):

        model_path = os.path.join(
            "models",
            "kmeans_model.pkl"
        )

        joblib.dump(
            self.kmeans,
            model_path
        )

        print("\nKMeans Model Saved Successfully")
    
    def visualize_clusters(self):

        plt.figure(figsize=(10,6))

        scatter = plt.scatter(
            self.rfm["Frequency"],
            self.rfm["Monetary"],
            c=self.rfm["Cluster"],
            cmap="viridis",
            s=40
        )

        plt.title("Customer Segments", fontsize=16)

        plt.xlabel("Frequency")

        plt.ylabel("Monetary")

        plt.colorbar(scatter, label="Cluster")

        plt.tight_layout()

        plt.savefig(
            "reports/images/customer_clusters.png",
            dpi=300
        )

        plt.show()

    def analyze_clusters(self):

        cluster_summary = self.rfm.groupby("Cluster")[[
            "Recency",
            "Frequency",
            "Monetary"
        ]].mean().round(2)

        print("\n========== Cluster Summary ==========\n")
        print(cluster_summary)

        cluster_summary.to_csv(
            "outputs/clean_data/cluster_summary.csv"
        )

        print("\nCluster Summary Saved Successfully")


if __name__ == "__main__":

    segment = CustomerSegmentation()

    segment.dataset_info()

    segment.scale_features()

    segment.elbow_method()

    segment.train_kmeans()

    segment.save_segmented_data()

    segment.save_model()

    segment.visualize_clusters()

    segment.analyze_clusters()