class HourlyPricing:
    def calculate(self, hours: int) -> int:
        return hours * 500


class DailyPricing:
    def calculate(self, hours: int) -> int:
        return hours * 700


class PricingFactory:
    def factory(self, pricing_type: str) -> HourlyPricing | DailyPricing:
        if pricing_type == "hourly":
            return HourlyPricing()
        elif pricing_type == "daily":
            return DailyPricing()

        raise ValueError(f"Unknown pricing type: {pricing_type}")


def calculate_pricing(hours: int, pricing_type: str) -> int:
    factory = PricingFactory()
    pricing = factory.factory(pricing_type)
    return pricing.calculate(hours)


if __name__ == "__main__":
    print(calculate_pricing(5, "hourly"))  # 2500
    print(calculate_pricing(5, "daily"))  # 3500
