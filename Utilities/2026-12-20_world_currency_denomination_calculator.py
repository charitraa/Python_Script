"""
World Currency Denomination Calculator

This script calculates the optimal breakdown of banknotes and coins 
for a given amount of money in various world currencies. It handles 
standard currency denominations using a greedy algorithm.
"""

def calculate_denominations(amount, currency_name):
    """
    Calculates the minimum number of denominations (bills/coins) 
    needed to make up a specific amount for a given currency.
    """
    # Dictionary of standard denominations for major currencies (sorted largest to smallest)
    denominations = {
        "USD": [100, 50, 20, 10, 5, 1, 0.25, 0.10, 0.05, 0.01],  # US Dollar
        "EUR": [500, 200, 100, 50, 20, 10, 5, 2, 1, 0.50, 0.20, 0.10, 0.05, 0.02, 0.01],  # Euro
        "JPY": [10000, 5000, 2000, 1000, 500, 100, 50, 10, 5, 1],  # Japanese Yen (no decimals commonly used)
        "GBP": [50, 20, 10, 5, 2, 1, 0.50, 0.20, 0.10, 0.05, 0.02, 0.01]  # British Pound
    }
    
    # Standardize currency code input
    currency = currency_name.upper()
    
    if currency not in denominations:
        return f"Error: Currency '{currency}' is not supported. Choose from: {list(denominations.keys())}"
    
    coins_and_bills = denominations[currency]
    breakdown = {}
    
    # Round amount to 2 decimal places to avoid floating point precision issues
    remaining_amount = round(float(amount), 2)
    
    for denom in coins_and_bills:
        if remaining_amount <= 0:
            break
            
        # Count how many of the current denomination fit into the remaining amount
        # Using round() prevents floating point accumulation errors (e.g., 0.3 // 0.1)
        count = int(round(remaining_amount, 2) // denom)
        
        if count > 0:
            breakdown[denom] = count
            remaining_amount = round(remaining_amount - (count * denom), 2)
            
    return breakdown

def display_result(amount, currency):
    """
    Formatted print function to display the denomination breakdown clearly.
    """
    print(f"\n--- Breakdown for {amount} {currency} ---")
    result = calculate_denominations(amount, currency)
    
    if isinstance(result, str):
        print(result)
        return

    for denom, count in result.items():
        # Distinguish between bills and coins based on typical values (using USD/EUR as a baseline logic)
        unit_type = "Bill/Note" if denom >= 1 else "Coin"
        print(f"{count} x {denom} ({unit_type})")


if __name__ == "__main__":
    # Example 1: USD breakdown
    display_result(487.63, "USD")
    
    # Example 2: EUR breakdown
    display_result(1234.56, "EUR")
    
    # Example 3: JPY breakdown (Yen has no fractional subunits in daily use)
    display_result(15430, "JPY")
    
    # Example 4: Unsupported currency test
    display_result(100.00, "XYZ")
