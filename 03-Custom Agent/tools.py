import datetime
import math

def get_current_time(city: str) -> str:
    """
    Returns the current time and date for a specified city or timezone.
    This is essential for time-sensitive queries.
    
    Args:
        city: The name of the city (e.g., 'Hyderabad', 'London').
    
    Returns:
        A string containing the current time in the specified location.
    """
    # NOTE: In a real app, you would use a timezone library like 'pytz'
    # For simplicity, we just return the current system time.
    return f"The current system time for {city} is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."

def calculate_square_root(number: float) -> str:
    """
    Calculates the square root of a positive number.
    
    Args:
        number: The positive number whose square root is to be calculated.
    
    Returns:
        A string with the calculated square root.
    """
    if number < 0:
        return "Error: Cannot calculate the square root of a negative number."
    return str(math.sqrt(number))

# A dictionary to map function names (strings) to the actual functions
AVAILABLE_FUNCTIONS = {
    "get_current_time": get_current_time,
    "calculate_square_root": calculate_square_root,
}