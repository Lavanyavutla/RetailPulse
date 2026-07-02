import pandas as pd
import os

class FeatureEngineering:

    def __init__(self, data_path="data"):

        self.data_path = data_path

        self.df = pd.read_csv(
            os.path.join(
                self.data_path,
                "cleaned_retail_data.csv"
            )
        )

        # Convert date columns
        date_columns = [
            "order_purchase_timestamp",
            "order_delivered_customer_date"
        ]

        for col in date_columns:
            self.df[col] = pd.to_datetime(
                self.df[col],
                errors="coerce"
            )

        print("Feature Engineering Dataset Loaded Successfully")
    
    def create_delivery_days(self):

        self.df["delivery_days"] = (
            self.df["order_delivered_customer_date"]
            -
            self.df["order_purchase_timestamp"]
        ).dt.days

        print("Delivery Days Feature Created")

    def create_order_value(self):

        self.df["order_value"] = self.df["payment_value"]

        print("Order Value Feature Created")
    
    def save_feature_data(self):

        self.create_delivery_days()

        self.create_order_value()

        self.create_rfm_dataset()

        output_path = os.path.join(
            "outputs",
            "clean_data",
            "feature_engineered_data.csv"
        )

        self.df.to_csv(
            output_path,
            index=False
        )

        print("Feature Engineered Dataset Saved Successfully")


    def create_rfm_dataset(self):

    # Latest purchase date in the dataset
        latest_date = self.df["order_purchase_timestamp"].max()

    # Create RFM table
        rfm = (
            self.df.groupby("customer_unique_id")
            .agg(
                Recency=(
                    "order_purchase_timestamp",
                lambda x: (latest_date - x.max()).days
                ),
                Frequency=(
                    "order_id",
                    "nunique"
                ),
                Monetary=(
                    "payment_value",
                    "sum"
                )
            )
            .reset_index()
        )

        print("\nRFM Dataset")
        print(rfm.head())

        # Save RFM dataset
        output_path = os.path.join(
            "outputs",
            "clean_data",
            "rfm_data.csv"
        )

        rfm.to_csv(
            output_path,
            index=False
        )

        print("\nRFM Dataset Saved Successfully")

    
if __name__ == "__main__":

    feature = FeatureEngineering()

    feature.save_feature_data()