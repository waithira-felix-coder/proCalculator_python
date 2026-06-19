class CurrencyConverter:
    RATES = {
        "USD": 1.00,
        "EUR": 0.92,
        "GBP": 0.80,
        "JPY": 145.62,
        "INR": 83.32,
        "KSH": 153.50,
    }

    @classmethod
    def convert(cls, amount, from_currency, to_currency):
        if from_currency not in cls.RATES or to_currency not in cls.RATES:
            raise ValueError("Unsupported currency")

        usd_value = amount / cls.RATES[from_currency]
        converted = usd_value * cls.RATES[to_currency]
        return converted