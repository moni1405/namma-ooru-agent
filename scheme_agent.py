
class SchemeAgent:
    def __init__(self):
        self.schemes = [
            {"name": "PM-KISAN", "amount": "Rs.6000 per year", "type": "Central"},
            {"name": "TN Crop Insurance", "amount": "Crop loss coverage", "type": "Tamil Nadu"},
            {"name": "PM Fasal Bima", "amount": "Insurance claim", "type": "Central"},
            {"name": "TN Free Electricity", "amount": "Free power for agriculture", "type": "Tamil Nadu"}
        ]

    def check_eligibility(self, farmer):
        return self.schemes

    def auto_fill_draft(self, scheme_name, farmer_name):
        return f"Application draft ready: {scheme_name} for {farmer_name}. Farmer confirmation needed before submit."

if __name__ == "__main__":
    agent = SchemeAgent()
    print(agent.check_eligibility("farmer"))
    print(agent.auto_fill_draft("PM-KISAN", "Farmer"))
