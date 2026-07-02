import pandas as pd
import os


class DataPreprocessor:

    def __init__(self, data_path="data"):
        self.data_path = data_path

    def load_data(self):
        """Load all datasets"""

        print("Loading datasets...")

        customers = pd.read_csv(os.path.join(self.data_path,
                                             "olist_customers_dataset.csv"))

        orders = pd.read_csv(os.path.join(self.data_path,
                                          "olist_orders_dataset.csv"))

        order_items = pd.read_csv(os.path.join(self.data_path,
                                               "olist_order_items_dataset.csv"))

        payments = pd.read_csv(os.path.join(self.data_path,
                                            "olist_order_payments_dataset.csv"))

        reviews = pd.read_csv(os.path.join(self.data_path,
                                           "olist_order_reviews_dataset.csv"))

        products = pd.read_csv(os.path.join(self.data_path,
                                            "olist_products_dataset.csv"))

        sellers = pd.read_csv(os.path.join(self.data_path,
                                           "olist_sellers_dataset.csv"))

        category = pd.read_csv(os.path.join(self.data_path,
                                            "product_category_name_translation.csv"))

        print("Datasets Loaded Successfully")

        return (customers,
                orders,
                order_items,
                payments,
                reviews,
                products,
                sellers,
                category)
    def merge_data(self):

        (customers,
         orders,
         order_items,
         payments,
         reviews,
         products,
         sellers,
         category) = self.load_data()

        print("Merging datasets...")

        df = orders.merge(customers,
                          on="customer_id",
                          how="left")

        df = df.merge(order_items,
                      on="order_id",
                      how="left")

        df = df.merge(products,
                      on="product_id",
                      how="left")

        df = df.merge(payments,
                      on="order_id",
                      how="left")

        df = df.merge(reviews,
                      on="order_id",
                      how="left")

        df = df.merge(sellers,
                      on="seller_id",
                      how="left")

        df = df.merge(category,
                      on="product_category_name",
                      how="left")

        print("Merge Completed")

        return df
    def clean_data(self):

        df = self.merge_data()

        print("Cleaning Data...")

        duplicates = df.duplicated().sum()
        print(f"Duplicate Rows : {duplicates}")

        df = df.drop_duplicates()

        date_columns = [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]

        for col in date_columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

        df["payment_value"] = df["payment_value"].fillna(0)

        df["review_score"] = df["review_score"].fillna(0)

        print("Cleaning Completed")

        return df
    def save_clean_data(self):

        df = self.clean_data()

        output_path = os.path.join(self.data_path,
                                   "cleaned_retail_data.csv")

        df.to_csv(output_path,
                  index=False)

        print(f"Dataset Saved Successfully at : {output_path}")
if __name__ == "__main__":

    processor = DataPreprocessor()

    processor.save_clean_data()