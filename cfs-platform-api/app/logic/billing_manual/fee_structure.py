import re
import json

_category_path = "data/category.json"
class FeeStructure:

    def __init__(self, category_json_path=_category_path):
        with open(category_json_path, "r", encoding="utf-8") as f:
            self.category_json = json.load(f)

        self.billing_keywords = {k.lower(): v for k, v in self.category_json.get("Billing frequency", {}).items()}
        self.fee_type_keywords = {k.lower(): v for k, v in self.category_json.get("Fee Type", {}).items()}

        # Fixed frequencies définies en dur ici
        self.fixed_terms = {
            "one-time", "daily", "weekly", "monthly",
            "quarterly", "semester", "yearly",
            "bi-weekly", "bi-monthly", "bi-annual"
        }

    @staticmethod
    def sentence_split(text: str) -> list:
        return re.split(r'[.!?]\s+', text.strip())

    def extract_fee_structure(self, bloc) -> dict:
        bloc_text = "\n".join(bloc)
        bloc_lower = bloc_text.lower()

        # Tokenize en phrases
        sentences = self.sentence_split(bloc_lower)

        # Récupère uniquement les phrases liées à la facturation
        billing_sentences = [s for s in sentences if re.search(r'\bbill(?:ed|s|ing)?\b|\bcharg(?:ed|es)?\b', s)]

        billing_frequency = None

        # Recherche d'une fréquence explicite
        for sentence in billing_sentences:
            for keyword, label in self.billing_keywords.items():
                if keyword in sentence:
                    billing_frequency = label
                    break
            if billing_frequency:
                break

        # Sinon, détection heuristique "volume", transaction et event
        frequency_patterns = {
            "Volume": [
                r'\bbilled (is )?(per|by) volume\b',
                r'rate is per volume'
            ],
            "Transaction": [
                r'\bbilled (is )?(per|by) transaction\b',
                r'rate is per transaction'
            ],
            "Event": [
                r'\bbilled (is )?(per|by) event\b',
                r'\brate is per event\b',
                r'\bper event violation\b',
                r'\bfee per event\b',
                r'\bcharged per event\b'
            ]
        }

        if billing_frequency is None:
            for sentence in billing_sentences:
                for freq, patterns in frequency_patterns.items():
                    if any(re.search(p, sentence, re.IGNORECASE) for p in patterns):
                        billing_frequency = freq
                        break
                if billing_frequency:
                    break

        # Déduction de la fee structure
        if billing_frequency is None:
            fee_structure = None  
        elif billing_frequency.lower() in self.fixed_terms:
            fee_structure = self.fee_type_keywords.get("fixed", "Fixed")
        else:
            fee_structure = self.fee_type_keywords.get("variable", "Variable")

        fee = {
            "Billing frequency": billing_frequency,
            "Fee Type": fee_structure
        }
        return fee