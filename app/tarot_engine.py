import json
import random

class TarotEngine:

    def __init__(self, json_path):
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.cards = data["cards"]

    def get_spread_count(self, spread_type: str) -> int:
        """Trả về số lá bài theo loại trải bài"""
        spreads = {
            "one_card": 1,
            "three_card": 3,
            "five_card": 5,
            "celtic_cross": 10,
            "horseshoe": 7,
        }
        return spreads.get(spread_type, 3)

    def draw_spread(self, spread_type: str):
        """Bốc bài theo loại trải bài"""
        count = self.get_spread_count(spread_type)
        selected = random.sample(self.cards, count)
        
        result = []
        for card in selected:
            result.append({
                "card": card,
                "reversed": random.choice([True, False])
            })
        return result

    def draw_cards(self, count=3):
        """Hàm cũ để tương thích"""
        return self.draw_spread("three_card")

    def get_meaning(self, card, reversed=False):
        meanings = card["meanings"]
        if reversed:
            if "shadow_vi" in meanings:
                return random.choice(meanings["shadow_vi"])
            return random.choice(meanings.get("shadow", ["Không có ý nghĩa"]))
        else:
            if "light_vi" in meanings:
                return random.choice(meanings["light_vi"])
            return random.choice(meanings.get("light", ["Không có ý nghĩa"]))