"""
Age Calculator Demo - Integration with Streamlit Dashboard
===========================================================
This demo shows how to integrate age calculation functionality
with the existing Store Inventory Dashboard.

Use case: Employee or Customer Management with Age Tracking
"""

import streamlit as st
import pandas as pd
from datetime import datetime, date
from age_calculator import AgeCalculator, calculate_age_simple, calculate_age_detailed


def create_age_calculator_page():
    """Create a Streamlit page for age calculation."""

    st.title("👤 Age Calculator - User Management")
    st.markdown("---")

    # Tab layout for different features
    tab1, tab2, tab3 = st.tabs(["Single User", "Bulk Upload", "About"])

    with tab1:
        st.subheader("Calculate Age for Single User")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Enter Date of Birth")

            # Input method selection
            input_method = st.radio(
                "Select Input Method:",
                ["Date Picker", "Manual Entry"],
                horizontal=True
            )

            if input_method == "Date Picker":
                dob = st.date_input(
                    "Select Date of Birth",
                    value=date(1990, 1, 1),
                    min_value=date(1900, 1, 1),
                    max_value=date.today()
                )
                day, month, year = dob.day, dob.month, dob.year
            else:
                col_day, col_month, col_year = st.columns(3)
                with col_day:
                    day = st.number_input("Day", min_value=1, max_value=31, value=15)
                with col_month:
                    month = st.number_input("Month", min_value=1, max_value=12, value=5)
                with col_year:
                    year = st.number_input("Year", min_value=1900, max_value=date.today().year, value=1990)

            user_name = st.text_input("User Name (Optional)", "")

            calculate_btn = st.button("🔢 Calculate Age", type="primary", use_container_width=True)

        with col2:
            st.markdown("#### Results")

            if calculate_btn:
                try:
                    calc = AgeCalculator()

                    # Validate date
                    if not calc.is_valid_date(day, month, year):
                        st.error("❌ Invalid date! Please check your input.")
                    else:
                        # Calculate age
                        age = calc.calculate_age(day, month, year)
                        age_detail = calc.calculate_detailed_age(day, month, year)
                        category = calc.get_age_category(age)

                        # Display results in nice format
                        st.success("✅ Age calculated successfully!")

                        if user_name:
                            st.markdown(f"**Name:** {user_name}")

                        st.markdown(f"**Date of Birth:** {day:02d}/{month:02d}/{year}")

                        # Age metrics
                        metric_col1, metric_col2, metric_col3 = st.columns(3)
                        with metric_col1:
                            st.metric("Years", age)
                        with metric_col2:
                            st.metric("Months", age_detail['months'])
                        with metric_col3:
                            st.metric("Days", age_detail['days'])

                        st.info(f"**Category:** {category}")

                        # Additional info
                        st.markdown("---")
                        st.markdown(f"**Complete Age:** {age_detail['years']} years, "
                                  f"{age_detail['months']} months, "
                                  f"{age_detail['days']} days")

                except ValueError as e:
                    st.error(f"❌ Error: {str(e)}")

    with tab2:
        st.subheader("Calculate Age for Multiple Users")
        st.markdown("Upload an Excel file with user data including DOB")

        # Show expected format
        with st.expander("📋 View Expected Excel Format"):
            sample_data = pd.DataFrame({
                'Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
                'Day': [15, 25, 5],
                'Month': [5, 7, 11],
                'Year': [1990, 1992, 1978],
                'Role': ['Manager', 'Staff', 'Supervisor']
            })
            st.dataframe(sample_data)
            st.markdown("**Required Columns:** Name, Day, Month, Year")

        uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx", "csv"], key="bulk_upload")

        if uploaded_file is not None:
            try:
                # Read file
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)

                # Check required columns
                required_cols = {'Day', 'Month', 'Year'}
                if not required_cols.issubset(df.columns):
                    st.error(f"❌ Missing required columns. Required: {required_cols}")
                else:
                    st.success("✅ File uploaded successfully!")

                    with st.spinner("Calculating ages..."):
                        calc = AgeCalculator()

                        # Calculate age for each row
                        ages = []
                        age_categories = []
                        detailed_ages = []

                        for idx, row in df.iterrows():
                            try:
                                day, month, year = int(row['Day']), int(row['Month']), int(row['Year'])

                                if calc.is_valid_date(day, month, year):
                                    age = calc.calculate_age(day, month, year)
                                    category = calc.get_age_category(age)
                                    age_detail = calc.calculate_detailed_age(day, month, year)
                                    detailed = f"{age_detail['years']}y {age_detail['months']}m {age_detail['days']}d"
                                else:
                                    age = None
                                    category = "Invalid Date"
                                    detailed = "N/A"
                            except:
                                age = None
                                category = "Error"
                                detailed = "N/A"

                            ages.append(age)
                            age_categories.append(category)
                            detailed_ages.append(detailed)

                        # Add calculated columns
                        df['Age (Years)'] = ages
                        df['Age Category'] = age_categories
                        df['Detailed Age'] = detailed_ages
                        df['Date of Birth'] = df.apply(lambda x: f"{int(x['Day']):02d}/{int(x['Month']):02d}/{int(x['Year'])}", axis=1)

                        # Display results
                        st.subheader("📊 Results")
                        st.dataframe(df, use_container_width=True)

                        # Summary statistics
                        st.subheader("📈 Summary Statistics")
                        col1, col2, col3, col4 = st.columns(4)

                        valid_ages = [a for a in ages if a is not None]

                        with col1:
                            st.metric("Total Users", len(df))
                        with col2:
                            st.metric("Average Age", f"{sum(valid_ages)/len(valid_ages):.1f}" if valid_ages else "N/A")
                        with col3:
                            st.metric("Min Age", min(valid_ages) if valid_ages else "N/A")
                        with col4:
                            st.metric("Max Age", max(valid_ages) if valid_ages else "N/A")

                        # Age distribution
                        st.subheader("📊 Age Category Distribution")
                        category_counts = df['Age Category'].value_counts()
                        st.bar_chart(category_counts)

                        # Download button
                        st.markdown("---")
                        from io import BytesIO
                        output = BytesIO()
                        with pd.ExcelWriter(output, engine='openpyxl') as writer:
                            df.to_excel(writer, index=False, sheet_name='User Ages')
                        output.seek(0)

                        st.download_button(
                            "📥 Download Results",
                            data=output,
                            file_name="user_ages_calculated.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )

            except Exception as e:
                st.error(f"❌ Error processing file: {e}")

    with tab3:
        st.subheader("📖 About Age Calculator")

        st.markdown("""
        ### Features

        This age calculator provides:

        - ✅ **Accurate Age Calculation**: Calculates exact age in years, months, and days
        - ✅ **Leap Year Support**: Correctly handles leap years (including Feb 29)
        - ✅ **Date Validation**: Validates all dates before calculation
        - ✅ **Multiple Input Formats**: Supports date picker and manual entry
        - ✅ **Bulk Processing**: Process multiple users from Excel/CSV files
        - ✅ **Age Categories**: Automatically categorizes by age group
        - ✅ **Export Results**: Download calculated results as Excel

        ### How to Use

        **Single User:**
        1. Choose input method (Date Picker or Manual Entry)
        2. Enter the date of birth
        3. Click "Calculate Age"
        4. View the detailed results

        **Bulk Upload:**
        1. Prepare an Excel file with columns: Day, Month, Year, Name (optional)
        2. Upload the file
        3. View calculated ages for all users
        4. Download the results

        ### Technical Details

        - **Calculation Method**: Standard age calculation accounting for leap years
        - **Date Range**: Supports dates from 1900 to present
        - **Accuracy**: Calculates to the exact day

        ### Use Cases

        - Employee age verification
        - Customer demographic analysis
        - Age-based eligibility checking
        - HR management and reporting
        - Statistical analysis

        ### Integration

        This module can be integrated with the Store Inventory Dashboard for:
        - Employee management
        - Customer tracking
        - Age-based analytics
        - Compliance reporting
        """)


# Main execution
if __name__ == "__main__":
    st.set_page_config(
        page_title="Age Calculator",
        page_icon="👤",
        layout="wide"
    )

    create_age_calculator_page()

    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: gray;'>"
        "Age Calculator Module | Integrated with Store Inventory Dashboard"
        "</div>",
        unsafe_allow_html=True
    )
