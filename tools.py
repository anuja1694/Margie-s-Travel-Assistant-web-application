travel_prices = {
    "new york": 2199,
    "san francisco": 1899,
    "london": 2499
}

def get_package_price(city):

    city = city.lower()

    if city in travel_prices:

        return (
            f"The package price "
            f"for {city.title()} "
            f"is ${travel_prices[city]}"
        )

    return "Package not found."