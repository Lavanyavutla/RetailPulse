import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

class RetailEDA:

    def __init__(self, data_path="data"):


        self.data_path = data_path

        self.df = pd.read_csv(
            os.path.join(
                self.data_path,
                "cleaned_retail_data.csv"
            )
        )
        date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
        ]

        for col in date_columns:
            self.df[col] = pd.to_datetime(self.df[col], errors="coerce")

        print("Dataset Loaded Successfully")
    def dataset_info(self):

        print("\nDataset Shape")
        print(self.df.shape)

        print("\nColumns")
        print(self.df.columns)

        print("\nMissing Values")
        print(self.df.isnull().sum())

        print("\nData Types")
        print(self.df.dtypes)
    def statistical_summary(self):

        print("\nStatistical Summary")

        print(self.df.describe(include="all"))



    def missing_values_chart(self):

    # Count missing values in each column
        missing = self.df.isnull().sum()

    # Keep only columns with missing values
        missing = missing[missing > 0]

    # Sort values in ascending order
        missing = missing.sort_values()

    # Create chart
        plt.figure(figsize=(12,6))

    # Draw horizontal bar chart
        plt.barh(missing.index, missing.values)

    # Chart title
        plt.title("Missing Values in Dataset")

    # Axis labels
        plt.xlabel("Number of Missing Values")
        plt.ylabel("Columns")

    # Make layout neat
        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/missing_values.png",
            dpi=300
        )

    # Display chart
        plt.show()


    def monthly_revenue_trend(self):

    # Create Year-Month column
        self.df["YearMonth"] = self.df["order_purchase_timestamp"].dt.to_period("M")

    # Group data by month and calculate total revenue
        monthly_sales = (
            self.df.groupby("YearMonth")["payment_value"]
            .sum()
            .reset_index()
        )

    # Convert Period object to string
        monthly_sales["YearMonth"] = monthly_sales["YearMonth"].astype(str)

    # Display first few rows in terminal
        print(monthly_sales.head())

    # Create chart
        plt.figure(figsize=(14,6))

        plt.plot(
            monthly_sales["YearMonth"],
            monthly_sales["payment_value"],
            marker="o",
            linewidth=2
        )

        plt.title("Monthly Revenue Trend", fontsize=16)

        plt.xlabel("Month")

        plt.ylabel("Revenue")

        plt.xticks(rotation=45)

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            "reports/images/monthly_revenue.png",
            dpi=300
        )

        plt.show()


    def top_product_categories(self):

    # Group by product category
        category_sales = (
            self.df.fillna({"product_category_name_english": "Unknown"})
            .groupby("product_category_name_english")["payment_value"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

    # Display in terminal
        print("\nTop 10 Product Categories")
        print(category_sales)

    # Create chart
        plt.figure(figsize=(12,6))

        plt.bar(
            category_sales.index,
            category_sales.values,
            color="teal"
        )

    # Title
        plt.title("Top 10 Product Categories by Revenue", fontsize=16)

    # Axis labels
        plt.xlabel("Product Category")
        plt.ylabel("Revenue")

    # Rotate labels
        plt.xticks(rotation=45, ha="right")

    # Improve spacing
        plt.tight_layout()

    # Save image
        plt.savefig(
            "reports/images/top_product_categories.png",
            dpi=300
    )

    # Show chart
        plt.show()

    def payment_distribution(self):

        payment_counts = (
            self.df["payment_type"]
            .value_counts()
        )

        print("\nPayment Distribution")
        print(payment_counts)

        plt.figure(figsize=(8,8))

        plt.pie(
        payment_counts.values,
        labels=payment_counts.index,
        autopct="%1.1f%%"
        )

        plt.title("Payment Method Distribution")

        plt.savefig(
            "reports/images/payment_distribution.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

    def order_status_analysis(self):

    # Count each order status
        status_counts = self.df["order_status"].value_counts()

    # Print results
        print("\nOrder Status Distribution")
        print(status_counts)

    # Create figure
        plt.figure(figsize=(10, 6))

    # Create bar chart
        plt.bar(
            status_counts.index,
            status_counts.values,
            color="cornflowerblue"
        )

    # Chart title
        plt.title("Order Status Distribution", fontsize=16)

    # Axis labels
        plt.xlabel("Order Status")
        plt.ylabel("Number of Orders")

    # Rotate x-axis labels
        plt.xticks(rotation=30)

    # Add value labels above each bar
        for i, value in enumerate(status_counts.values):
            plt.text(i, value, str(value),
                    ha="center",
                    va="bottom",
                    fontsize=9)

    # Improve spacing
        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/order_status_distribution.png",
            dpi=300
        )

    # Display chart
        plt.show()

    def review_score_analysis(self):

    # Count review scores
        review_counts = self.df["review_score"].value_counts().sort_index()

    # Print in terminal
        print("\nCustomer Review Scores")
        print(review_counts)

    # Create figure
        plt.figure(figsize=(8,6))

    # Create bar chart
        plt.bar(
            review_counts.index.astype(str),
            review_counts.values,
            color="mediumseagreen"
        )

    # Add value labels
        for i, value in enumerate(review_counts.values):
            plt.text(
                i,
                value,
                str(value),
                ha="center",
                va="bottom",
                fontsize=9
         )

    # Title and labels
        plt.title("Customer Review Score Distribution", fontsize=16)
        plt.xlabel("Review Score")
        plt.ylabel("Number of Reviews")

        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/review_score_distribution.png",
            dpi=300
        )

    # Display chart
        plt.show()

    def delivery_time_analysis(self):

    # Calculate delivery time in days
        self.df["delivery_days"] = (
            self.df["order_delivered_customer_date"] -
            self.df["order_purchase_timestamp"]
        ).dt.days

    # Remove invalid or missing values
        delivery = self.df["delivery_days"].dropna()

    # Print statistics
        print("\nDelivery Time Statistics")
        print(delivery.describe())

    # Create chart
        plt.figure(figsize=(10,6))

        plt.hist(
            delivery,
            bins=30,
            color="orange",
            edgecolor="black"
        )

        plt.title("Delivery Time Distribution", fontsize=16)
        plt.xlabel("Delivery Time (Days)")
        plt.ylabel("Number of Orders")

        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/delivery_time_distribution.png",
            dpi=300
        )

        plt.show()

    def top_customers_by_spending(self):

    # Group by customer and calculate total spending
        customer_spending = (
            self.df.groupby("customer_unique_id")["payment_value"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

    # Print results
        print("\nTop 10 Customers by Spending")
        print(customer_spending)

    # Create figure
        plt.figure(figsize=(12,6))

    # Create horizontal bar chart
        plt.barh(
            customer_spending.index.astype(str),
            customer_spending.values,
            color="darkcyan"
        )

    # Highest spender on top
        plt.gca().invert_yaxis()

    # Add value labels
        for i, value in enumerate(customer_spending.values):
            plt.text(
            value,
            i,
            f"{value:.2f}",
            va="center",
            fontsize=9
            )

    # Chart title
        plt.title("Top 10 Customers by Spending", fontsize=16)

    # Axis labels
        plt.xlabel("Total Spending")
        plt.ylabel("Customer ID")

        plt.tight_layout()

    # Save chart
        plt.savefig(
            "reports/images/top_customers_spending.png",
        dpi=300
        )

    # Display chart
        plt.show()

    def customer_distribution_by_state(self):

    # Count customers in each state
        state_counts = (
            self.df["customer_state"]
            .value_counts()
            .head(10)
        )

    # Print results
        print("\nTop 10 States by Number of Customers")
        print(state_counts)

    # Create figure
        plt.figure(figsize=(12,6))

    # Create bar chart
        plt.bar(
            state_counts.index,
            state_counts.values,
            color="royalblue"
        )

    # Add values above bars
        for i, value in enumerate(state_counts.values):
            plt.text(
                i,
                value,
                str(value),
                ha="center",
                va="bottom",
                fontsize=9
            )

    # Title
        plt.title("Top 10 States by Customer Count", fontsize=16)

    # Axis labels
        plt.xlabel("State")
        plt.ylabel("Number of Customers")

        plt.tight_layout()

    # Save image
        plt.savefig(
            "reports/images/customer_distribution_by_state.png",
            dpi=300
        )

    # Display chart
        plt.show()
    

    
if __name__ == "__main__":

    eda = RetailEDA()

    eda.dataset_info()

    eda.statistical_summary()

    eda.missing_values_chart()

    eda.monthly_revenue_trend()

    eda.top_product_categories()

    eda.payment_distribution()

    eda.order_status_analysis()

    eda.review_score_analysis()

    eda.delivery_time_analysis()

    eda.top_customers_by_spending()

    eda.customer_distribution_by_state()