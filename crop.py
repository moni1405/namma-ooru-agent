

class CropDoctorAgent:
    def __init__(self):
        self.name = "Crop Doctor Agent"
        self.diseases = {
            "leaf_spot": {"medicine": "Mancozeb", "dosage": "2g per 1 litre water"},
            "yellow_leaf": {"medicine": "Neem Oil", "dosage": "5ml per 1 litre water"},
            "stem_borer": {"medicine": "Chlorantraniliprole", "dosage": "0.4ml per 1 litre water"}
        }

    def diagnose(self, image_path):
        # Vision model image analysis
        disease = "leaf_spot"
        return self.diseases[disease]

    def order_medicine(self, medicine, shop="Namakkal Agro Shop"):
        # WhatsApp order trigger to local shop
        return f"Order ready: {medicine} from {shop}. Farmer confirmation needed."

if __name__ == "__main__":
    agent = CropDoctorAgent()
    result = agent.diagnose("leaf.jpg")
    print(result)
    print(agent.order_medicine(result["medicine"]))
