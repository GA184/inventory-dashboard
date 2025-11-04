"""
Age Calculator Module
=====================
This module provides functions to calculate age from date of birth (DOB)
including day, month, and year.

Features:
- Calculate exact age in years
- Calculate age in years, months, and days
- Handle leap years correctly
- Support multiple date input formats
- Validate date inputs
"""

from datetime import datetime, date
from typing import Union, Tuple, Dict


class AgeCalculator:
    """A class to calculate age from date of birth."""

    @staticmethod
    def calculate_age(day: int, month: int, year: int,
                      reference_date: Union[date, None] = None) -> int:
        """
        Calculate age in years from date of birth.

        Args:
            day: Day of birth (1-31)
            month: Month of birth (1-12)
            year: Year of birth
            reference_date: Optional reference date (defaults to today)

        Returns:
            Age in complete years

        Raises:
            ValueError: If the date is invalid or in the future

        Example:
            >>> calc = AgeCalculator()
            >>> age = calc.calculate_age(15, 5, 1990)
            >>> print(f"Age: {age} years")
        """
        try:
            birth_date = date(year, month, day)
        except ValueError as e:
            raise ValueError(f"Invalid date provided: {e}")

        if reference_date is None:
            reference_date = date.today()

        if birth_date > reference_date:
            raise ValueError("Date of birth cannot be in the future")

        # Calculate age
        age = reference_date.year - birth_date.year

        # Adjust if birthday hasn't occurred this year
        if (reference_date.month, reference_date.day) < (birth_date.month, birth_date.day):
            age -= 1

        return age

    @staticmethod
    def calculate_detailed_age(day: int, month: int, year: int,
                              reference_date: Union[date, None] = None) -> Dict[str, int]:
        """
        Calculate detailed age including years, months, and days.

        Args:
            day: Day of birth (1-31)
            month: Month of birth (1-12)
            year: Year of birth
            reference_date: Optional reference date (defaults to today)

        Returns:
            Dictionary with 'years', 'months', and 'days'

        Example:
            >>> calc = AgeCalculator()
            >>> age = calc.calculate_detailed_age(15, 5, 1990)
            >>> print(f"Age: {age['years']} years, {age['months']} months, {age['days']} days")
        """
        try:
            birth_date = date(year, month, day)
        except ValueError as e:
            raise ValueError(f"Invalid date provided: {e}")

        if reference_date is None:
            reference_date = date.today()

        if birth_date > reference_date:
            raise ValueError("Date of birth cannot be in the future")

        # Calculate years
        years = reference_date.year - birth_date.year

        # Calculate months
        months = reference_date.month - birth_date.month

        # Calculate days
        days = reference_date.day - birth_date.day

        # Adjust for negative days
        if days < 0:
            months -= 1
            # Get days in previous month
            if reference_date.month == 1:
                prev_month = 12
                prev_year = reference_date.year - 1
            else:
                prev_month = reference_date.month - 1
                prev_year = reference_date.year

            # Calculate days in previous month
            if prev_month in [1, 3, 5, 7, 8, 10, 12]:
                days_in_prev_month = 31
            elif prev_month in [4, 6, 9, 11]:
                days_in_prev_month = 30
            else:  # February
                if (prev_year % 4 == 0 and prev_year % 100 != 0) or (prev_year % 400 == 0):
                    days_in_prev_month = 29
                else:
                    days_in_prev_month = 28

            days += days_in_prev_month

        # Adjust for negative months
        if months < 0:
            years -= 1
            months += 12

        return {
            'years': years,
            'months': months,
            'days': days
        }

    @staticmethod
    def calculate_age_from_string(date_string: str,
                                  date_format: str = "%Y-%m-%d",
                                  reference_date: Union[date, None] = None) -> int:
        """
        Calculate age from a date string.

        Args:
            date_string: Date string (e.g., "1990-05-15")
            date_format: Format of the date string (default: "%Y-%m-%d")
            reference_date: Optional reference date (defaults to today)

        Returns:
            Age in complete years

        Common date formats:
            - "%Y-%m-%d" for "1990-05-15"
            - "%d/%m/%Y" for "15/05/1990"
            - "%m/%d/%Y" for "05/15/1990"
            - "%d-%m-%Y" for "15-05-1990"

        Example:
            >>> calc = AgeCalculator()
            >>> age = calc.calculate_age_from_string("1990-05-15")
            >>> print(f"Age: {age} years")
        """
        try:
            birth_date = datetime.strptime(date_string, date_format).date()
        except ValueError as e:
            raise ValueError(f"Invalid date string or format: {e}")

        return AgeCalculator.calculate_age(
            birth_date.day,
            birth_date.month,
            birth_date.year,
            reference_date
        )

    @staticmethod
    def is_valid_date(day: int, month: int, year: int) -> bool:
        """
        Check if the provided date is valid.

        Args:
            day: Day (1-31)
            month: Month (1-12)
            year: Year

        Returns:
            True if valid, False otherwise

        Example:
            >>> calc = AgeCalculator()
            >>> print(calc.is_valid_date(29, 2, 2020))  # True (leap year)
            >>> print(calc.is_valid_date(29, 2, 2021))  # False (not leap year)
        """
        try:
            date(year, month, day)
            return True
        except ValueError:
            return False

    @staticmethod
    def get_age_category(age: int) -> str:
        """
        Categorize age into standard groups.

        Args:
            age: Age in years

        Returns:
            Age category as string

        Example:
            >>> calc = AgeCalculator()
            >>> category = calc.get_age_category(25)
            >>> print(category)  # "Adult (18-64)"
        """
        if age < 0:
            return "Invalid"
        elif age < 13:
            return "Child (0-12)"
        elif age < 18:
            return "Teenager (13-17)"
        elif age < 65:
            return "Adult (18-64)"
        else:
            return "Senior (65+)"


def calculate_age_simple(day: int, month: int, year: int) -> int:
    """
    Simple function to calculate age in years.

    Args:
        day: Day of birth (1-31)
        month: Month of birth (1-12)
        year: Year of birth

    Returns:
        Age in complete years

    Example:
        >>> age = calculate_age_simple(15, 5, 1990)
        >>> print(f"Age: {age} years")
    """
    return AgeCalculator.calculate_age(day, month, year)


def calculate_age_detailed(day: int, month: int, year: int) -> str:
    """
    Calculate detailed age and return as formatted string.

    Args:
        day: Day of birth (1-31)
        month: Month of birth (1-12)
        year: Year of birth

    Returns:
        Formatted string with years, months, and days

    Example:
        >>> age_str = calculate_age_detailed(15, 5, 1990)
        >>> print(age_str)  # "34 years, 5 months, 20 days"
    """
    age_dict = AgeCalculator.calculate_detailed_age(day, month, year)
    return f"{age_dict['years']} years, {age_dict['months']} months, {age_dict['days']} days"


# Example usage and testing
if __name__ == "__main__":
    print("=" * 60)
    print("AGE CALCULATOR - EXAMPLE USAGE")
    print("=" * 60)

    # Example 1: Calculate simple age
    print("\n1. Simple Age Calculation:")
    print("-" * 40)
    day, month, year = 15, 5, 1990
    age = calculate_age_simple(day, month, year)
    print(f"Date of Birth: {day:02d}/{month:02d}/{year}")
    print(f"Age: {age} years")

    # Example 2: Calculate detailed age
    print("\n2. Detailed Age Calculation:")
    print("-" * 40)
    calc = AgeCalculator()
    age_detail = calc.calculate_detailed_age(day, month, year)
    print(f"Date of Birth: {day:02d}/{month:02d}/{year}")
    print(f"Age: {age_detail['years']} years, {age_detail['months']} months, {age_detail['days']} days")

    # Example 3: Age from string
    print("\n3. Age from Date String:")
    print("-" * 40)
    date_str = "1995-08-25"
    age = calc.calculate_age_from_string(date_str, "%Y-%m-%d")
    print(f"Date String: {date_str}")
    print(f"Age: {age} years")

    # Example 4: Different date format
    print("\n4. Different Date Format (DD/MM/YYYY):")
    print("-" * 40)
    date_str = "20/12/1985"
    age = calc.calculate_age_from_string(date_str, "%d/%m/%Y")
    print(f"Date String: {date_str}")
    print(f"Age: {age} years")

    # Example 5: Age category
    print("\n5. Age Category:")
    print("-" * 40)
    ages = [5, 15, 30, 70]
    for test_age in ages:
        category = calc.get_age_category(test_age)
        print(f"Age {test_age}: {category}")

    # Example 6: Validate dates
    print("\n6. Date Validation:")
    print("-" * 40)
    test_dates = [
        (29, 2, 2020),  # Valid leap year
        (29, 2, 2021),  # Invalid - not leap year
        (31, 4, 2020),  # Invalid - April has 30 days
        (15, 13, 2020), # Invalid - month > 12
    ]

    for d, m, y in test_dates:
        is_valid = calc.is_valid_date(d, m, y)
        print(f"{d:02d}/{m:02d}/{y}: {'Valid' if is_valid else 'Invalid'}")

    # Example 7: Multiple users
    print("\n7. Calculate Age for Multiple Users:")
    print("-" * 40)
    users = [
        {"name": "John Doe", "dob": (10, 3, 1985)},
        {"name": "Jane Smith", "dob": (25, 7, 1992)},
        {"name": "Bob Johnson", "dob": (5, 11, 1978)},
    ]

    for user in users:
        day, month, year = user["dob"]
        age = calculate_age_simple(day, month, year)
        category = calc.get_age_category(age)
        print(f"{user['name']}: {age} years - {category}")

    print("\n" + "=" * 60)
    print("EXAMPLES COMPLETED")
    print("=" * 60)
