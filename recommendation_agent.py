class RecommendationAgent:
    def __init__(self, data):
        self.data = data

    def suggest_strategy(self):
        last_month = self.data.iloc[-1]
        recommendations = []
        if last_month['Sales'] < last_month['Expenses']:
            recommendations.append("Reduce Expenses or Boost Sales")
        if last_month['Customers'] < 250:
            recommendations.append("Increase Marketing to attract customers")
        return recommendations
