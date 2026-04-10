from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
import pandas as pd

# Load dataset
df = pd.read_csv("hr_data.csv")

class ActionHighestSalary(Action):
    def name(self):
        return "action_highest_salary"

    def run(self, dispatcher, tracker, domain):
        emp = df.loc[df['Salary'].idxmax()]
        dispatcher.utter_message(
            text=f"{emp['Name']} has highest salary: {emp['Salary']}"
        )
        return []

class ActionAvgPerformance(Action):
    def name(self):
        return "action_avg_performance"

    def run(self, dispatcher, tracker, domain):
        avg = df['Performance'].mean()
        dispatcher.utter_message(
            text=f"Average performance rating is {round(avg,2)}"
        )
        return []

class ActionAttritionRate(Action):
    def name(self):
        return "action_attrition_rate"

    def run(self, dispatcher, tracker, domain):
        rate = (df['Attrition'].value_counts(normalize=True)['Yes']) * 100
        dispatcher.utter_message(
            text=f"Attrition rate is {round(rate,2)}%"
        )
        return []
