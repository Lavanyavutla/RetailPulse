import pandas as pd
import matplotlib.pyplot as plt
import os
from prophet import Prophet
class SalesForecast:

    def __init__(self):

        self.df = pd.read_csv(
            "outputs/clean_data/feature_engineered_data.csv"
        )

        self.df["order_purchase_timestamp"] = pd.to_datetime(
            self.df["order_purchase_timestamp"]
        )

        print("Dataset Loaded Successfully")

    def prepare_data(self):

        self.sales = self.df.groupby(
            self.df["order_purchase_timestamp"].dt.date
        )["payment_value"].sum().reset_index()

        self.sales.columns = ["ds", "y"]

        self.sales["ds"] = pd.to_datetime(self.sales["ds"])

        print("\nDaily Sales Prepared")

        print(self.sales.head())
    
    def train_model(self):

        # Create Prophet model
        self.model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False
        )

        # Train model
        self.model.fit(self.sales)

        print("\nProphet Model Trained Successfully")

    def make_predictions(self):

        # Predict next 30 days
        future = self.model.make_future_dataframe(periods=30)

        self.forecast = self.model.predict(future)

        print("\nForecast Created Successfully")

        print(self.forecast[["ds", "yhat"]].tail())

    def save_forecast(self):

        self.forecast.to_csv(
            "outputs/predictions/sales_forecast.csv",
            index=False
        )

        print("\nForecast Saved Successfully")

    def visualize_forecast(self):

        fig = self.model.plot(self.forecast)

        plt.title("30-Day Sales Forecast", fontsize=16)

        plt.xlabel("Date")

        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig(
            "reports/images/sales_forecast.png",
            dpi=300
        )

        plt.show()

if __name__ == "__main__":

    forecast = SalesForecast()

    forecast.prepare_data()

    forecast.train_model()

    forecast.make_predictions()

    forecast.save_forecast()

    forecast.visualize_forecast()