import ru_local as RU


def create_categories() -> dict:
    """
        Create a dictionary of transaction categories with their associated keywords.

        Returns:
            dict: Dictionary where keys are category names and values are lists
                  of keywords associated with each category.
        """
    categories = {
        RU.SUPERMARKETS: RU.SUPERMARKETS_NAMES,

        RU.FAST_FOOD: RU.FAST_FOOD_NAMES,

        RU.RESTAURANT: RU.RESTAURANT_NAMES,

        RU.TAXI: RU.TAXI_NAMES,

        RU.CARSHARING: RU.CARSHARING_NAMES,

        RU.PUBLIC_TRANSPORT: RU.PUBLIC_TRANSPORT_NAMES,

        RU.UTILITIES: RU.UTILITIES_NAMES,

        RU.MOBILE: RU.MOBILE_NAMES,

        RU.ONLINE_CINEMA: RU.ONLINE_CINEMA_NAMES,

        RU.ONLINE_SERVICES: RU.ONLINE_SERVICES_NAMES,

        RU.MARKETPLACES: RU.MARKETPLACES_NAMES,

        RU.ENTERTAINMENT: RU.ENTERTAINMENT_NAMES,

        RU.ELECTRONICS: RU.ELECTRONICS_NAMES,

        RU.SALARY: RU.SALARY_NAMES,

        RU.TRANSFERS: RU.TRANSFERS_NAMES
    }
    return categories


def categorize_transaction(description: str, categories: dict) -> str:
    """
        Categorize a transaction based on its description.

        Args:
            description (str): Transaction description text
            categories (dict): Dictionary of categories and their keywords

        Returns:
            str: Category name if a match is found, otherwise "Other"
        """
    lower_descr = description.lower()
    for category, key_words in categories.items():
        if any(key_word in lower_descr for key_word in key_words):
            return category
    return RU.OTHER


def categorize_all_transactions(transactions: list) -> list:
    """
       Categorize all transactions in the provided list.

       Args:
           transactions (list): List of transaction dictionaries

       Returns:
           list: List of transactions with added 'Category' field
       """
    all_categories = create_categories()
    update_transactions = []

    for transaction in transactions:
        description = transaction[RU.DESCRIPTION]
        category = categorize_transaction(description, all_categories)
        transaction[RU.CATEGORY] = category
        update_transactions.append(transaction)

    return update_transactions
