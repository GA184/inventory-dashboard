# Age Calculator Module

A comprehensive Python module for calculating user age based on date of birth (day, month, and year).

## Features

✅ **Accurate Age Calculation**: Calculate exact age in years
✅ **Detailed Age**: Get age in years, months, and days
✅ **Leap Year Support**: Correctly handles leap years and February 29th
✅ **Date Validation**: Validates dates before calculation
✅ **Multiple Input Formats**: Support for various date string formats
✅ **Age Categorization**: Automatically categorizes by age group
✅ **Streamlit Integration**: Ready-to-use dashboard interface

---

## Quick Start

### Basic Usage

```python
from age_calculator import calculate_age_simple, AgeCalculator

# Simple age calculation
age = calculate_age_simple(day=15, month=5, year=1990)
print(f"Age: {age} years")  # Output: Age: 35 years
```

### Detailed Age Calculation

```python
from age_calculator import AgeCalculator

calc = AgeCalculator()

# Get detailed age (years, months, days)
age_detail = calc.calculate_detailed_age(day=15, month=5, year=1990)
print(f"Age: {age_detail['years']} years, {age_detail['months']} months, {age_detail['days']} days")
```

### Calculate Age from Date String

```python
from age_calculator import AgeCalculator

calc = AgeCalculator()

# From YYYY-MM-DD format
age = calc.calculate_age_from_string("1990-05-15", "%Y-%m-%d")

# From DD/MM/YYYY format
age = calc.calculate_age_from_string("15/05/1990", "%d/%m/%Y")

# From MM/DD/YYYY format (US style)
age = calc.calculate_age_from_string("05/15/1990", "%m/%d/%Y")
```

---

## API Reference

### Class: `AgeCalculator`

#### Methods

##### `calculate_age(day, month, year, reference_date=None)`
Calculate age in complete years.

**Parameters:**
- `day` (int): Day of birth (1-31)
- `month` (int): Month of birth (1-12)
- `year` (int): Year of birth
- `reference_date` (date, optional): Reference date (defaults to today)

**Returns:** `int` - Age in years

**Example:**
```python
calc = AgeCalculator()
age = calc.calculate_age(15, 5, 1990)
print(age)  # 35
```

---

##### `calculate_detailed_age(day, month, year, reference_date=None)`
Calculate detailed age including years, months, and days.

**Parameters:**
- `day` (int): Day of birth (1-31)
- `month` (int): Month of birth (1-12)
- `year` (int): Year of birth
- `reference_date` (date, optional): Reference date (defaults to today)

**Returns:** `dict` - Dictionary with 'years', 'months', and 'days'

**Example:**
```python
calc = AgeCalculator()
age = calc.calculate_detailed_age(15, 5, 1990)
print(age)  # {'years': 35, 'months': 5, 'days': 20}
```

---

##### `calculate_age_from_string(date_string, date_format="%Y-%m-%d", reference_date=None)`
Calculate age from a date string.

**Parameters:**
- `date_string` (str): Date as string
- `date_format` (str): Format of the date string
- `reference_date` (date, optional): Reference date (defaults to today)

**Returns:** `int` - Age in years

**Common Date Formats:**
- `"%Y-%m-%d"` → "1990-05-15"
- `"%d/%m/%Y"` → "15/05/1990"
- `"%m/%d/%Y"` → "05/15/1990"
- `"%d-%m-%Y"` → "15-05-1990"

**Example:**
```python
calc = AgeCalculator()
age = calc.calculate_age_from_string("1990-05-15", "%Y-%m-%d")
print(age)  # 35
```

---

##### `is_valid_date(day, month, year)`
Check if a date is valid.

**Parameters:**
- `day` (int): Day (1-31)
- `month` (int): Month (1-12)
- `year` (int): Year

**Returns:** `bool` - True if valid, False otherwise

**Example:**
```python
calc = AgeCalculator()
print(calc.is_valid_date(29, 2, 2020))  # True (leap year)
print(calc.is_valid_date(29, 2, 2021))  # False (not leap year)
```

---

##### `get_age_category(age)`
Categorize age into standard groups.

**Parameters:**
- `age` (int): Age in years

**Returns:** `str` - Age category

**Categories:**
- "Child (0-12)" - Ages 0-12
- "Teenager (13-17)" - Ages 13-17
- "Adult (18-64)" - Ages 18-64
- "Senior (65+)" - Ages 65+

**Example:**
```python
calc = AgeCalculator()
category = calc.get_age_category(25)
print(category)  # "Adult (18-64)"
```

---

## Standalone Functions

### `calculate_age_simple(day, month, year)`
Simple function to calculate age in years without creating a class instance.

**Example:**
```python
from age_calculator import calculate_age_simple

age = calculate_age_simple(15, 5, 1990)
print(f"Age: {age} years")
```

### `calculate_age_detailed(day, month, year)`
Calculate detailed age and return as formatted string.

**Example:**
```python
from age_calculator import calculate_age_detailed

age_str = calculate_age_detailed(15, 5, 1990)
print(age_str)  # "35 years, 5 months, 20 days"
```

---

## Streamlit Dashboard

### Running the Demo App

```bash
streamlit run age_calculator_demo.py
```

### Features:
- **Single User Calculator**: Calculate age for individual users with date picker or manual entry
- **Bulk Upload**: Process Excel/CSV files with multiple users
- **Age Categories**: Automatic age group classification
- **Export Results**: Download calculated results as Excel

### Expected Excel Format for Bulk Upload:

| Name | Day | Month | Year | Role |
|------|-----|-------|------|------|
| John Doe | 15 | 5 | 1990 | Manager |
| Jane Smith | 25 | 7 | 1992 | Staff |

**Required columns:** Day, Month, Year
**Optional columns:** Name, Role, or any other data

---

## Testing

Run the built-in tests:

```bash
python age_calculator.py
```

This will run comprehensive examples showing:
1. Simple age calculation
2. Detailed age calculation
3. Age from date strings
4. Different date formats
5. Age categorization
6. Date validation
7. Bulk user processing

---

## Use Cases

### Employee Management
```python
from age_calculator import AgeCalculator

calc = AgeCalculator()

employees = [
    {"name": "John Doe", "dob": (10, 3, 1985)},
    {"name": "Jane Smith", "dob": (25, 7, 1992)},
]

for emp in employees:
    day, month, year = emp["dob"]
    age = calc.calculate_age(day, month, year)
    category = calc.get_age_category(age)
    print(f"{emp['name']}: {age} years - {category}")
```

### Age Verification
```python
from age_calculator import calculate_age_simple

def is_eligible_to_vote(day, month, year):
    age = calculate_age_simple(day, month, year)
    return age >= 18

def is_senior_citizen(day, month, year):
    age = calculate_age_simple(day, month, year)
    return age >= 65
```

### Customer Demographics
```python
import pandas as pd
from age_calculator import AgeCalculator

calc = AgeCalculator()

# Process customer data
df = pd.read_excel("customers.xlsx")
df['Age'] = df.apply(lambda x: calc.calculate_age(x['Day'], x['Month'], x['Year']), axis=1)
df['Category'] = df['Age'].apply(calc.get_age_category)

# Analyze age distribution
print(df['Category'].value_counts())
```

---

## Error Handling

The module includes comprehensive error handling:

```python
from age_calculator import AgeCalculator

calc = AgeCalculator()

try:
    age = calc.calculate_age(31, 2, 2020)  # Invalid date
except ValueError as e:
    print(f"Error: {e}")  # Error: Invalid date provided

try:
    age = calc.calculate_age(1, 1, 2030)  # Future date
except ValueError as e:
    print(f"Error: {e}")  # Error: Date of birth cannot be in the future
```

---

## Integration with Store Inventory Dashboard

This age calculator can be integrated with the existing Store Inventory Dashboard for:

- **Employee Management**: Track employee ages and tenure
- **Customer Demographics**: Analyze customer age distributions
- **Compliance**: Age-based eligibility verification
- **HR Reporting**: Generate age-based reports and analytics

---

## Requirements

```
pandas
openpyxl
streamlit (for dashboard)
```

Install dependencies:
```bash
pip install pandas openpyxl streamlit
```

---

## Technical Details

- **Date Range**: Supports dates from 1900 to present
- **Leap Year Handling**: Correctly handles leap years including century rules
- **Precision**: Calculates to the exact day
- **Time Complexity**: O(1) for all calculations
- **Thread Safe**: All methods are stateless and thread-safe

---

## Examples Output

```
============================================================
AGE CALCULATOR - EXAMPLE USAGE
============================================================

1. Simple Age Calculation:
----------------------------------------
Date of Birth: 15/05/1990
Age: 35 years

2. Detailed Age Calculation:
----------------------------------------
Date of Birth: 15/05/1990
Age: 35 years, 5 months, 20 days

3. Age from Date String:
----------------------------------------
Date String: 1995-08-25
Age: 30 years

4. Age Category:
----------------------------------------
Age 5: Child (0-12)
Age 15: Teenager (13-17)
Age 30: Adult (18-64)
Age 70: Senior (65+)
```

---

## License

This module is part of the Store Inventory Dashboard project.

---

## Support

For issues or questions, please refer to the main project documentation.
