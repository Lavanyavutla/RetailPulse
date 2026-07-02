import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

class InventoryAnalysis:

    def __init__(self):

        self.df = pd.read_csv(
            "outputs/clean_data/feature_engineered_data.csv"
        )

        print("Dataset Loaded Successfully")

    def top_products(self):

        top_products = (
            self.df
            .groupby("product_category_name_english")["payment_value"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        print("\nTop 10 Product Categories")

        print(top_products)

        self.top_products = top_products

    def visualize_top_products(self):

        plt.figure(figsize=(12,6))

        self.top_products.plot(
            kind="bar",
            color="steelblue"
        )

        plt.title("Top Product Categories by Revenue")

        plt.xlabel("Product Category")

        plt.ylabel("Revenue")

        plt.xticks(rotation=45, ha="right")

        plt.tight_layout()

        plt.savefig(
            "reports/images/top_inventory_products.png",
            dpi=300
        )

        plt.show()

    def save_results(self):

        self.top_products.to_csv(
            "outputs/predictions/top_inventory_products.csv"
        )

        print("\nInventory Report Saved Successfully")

if __name__ == "__main__":

    inventory = InventoryAnalysis()

    inventory.top_products()

    inventory.visualize_top_products()

    inventory.save_results()