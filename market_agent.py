
class MarketAgent:
    def __init__(self, district="Namakkal"):
        self.district = district
        self.mandi_rates = {
            "tomato": 28,
            "onion": 35,
            "turmeric": 7200,
            "banana": 45
        }

    def get_rate(self, crop):
        rate = self.mandi_rates.get(crop.lower(), "Rate not available")
        return f"{self.district} Mandi: {crop} - Rs.{rate} per kg"

    def connect_buyer(self, crop):
        return f"Buyer found near {self.district} for {crop}. Farmer confirmation needed."

if __name__ == "__main__":
    agent = MarketAgent()
    print(agent.get_rate("tomato"))
    print(agent.connect_buyer("tomato"))
