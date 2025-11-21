class RiskAgent:
    def __init__(self, data):
        self.data = data

    def check_risk(self):
        last_month = self.data.iloc[-1]
        risks = []
        if last_month['Sales'] < last_month['Expenses']:
            risks.append("Financial Loss Risk")
        if last_month['Customers'] < 100:
            risks.append("Low Customer Engagement Risk")
        return risks
