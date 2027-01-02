
# This file creates charts for expense data.
import matplotlib.pyplot as plt


# This function creates a pie chart for expense categories.
def show_category_chart(totals, month):
    """Show a pie chart of expenses by category."""

    # I get category names and their total amounts.
    categories = list(totals.keys())
    amounts = list(totals.values())

    # I create the pie chart.
    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%"
    )

    # I add a title to the chart.
    plt.title(f"Expenses by Category - {month}")

    # I display the chart.
    plt.show()


# This function creates a bar chart for monthly expenses.
def show_monthly_chart(monthly_totals):
    """Show a bar chart of monthly expenses."""

    # I sort the months from oldest to newest.
    months = sorted(monthly_totals.keys())

    # I get the total amounts for each month.
    amounts = [monthly_totals[month] for month in months]

    # I create the bar chart.
    plt.bar(months, amounts)

    # I add a title and axis labels.
    plt.title("Monthly Expenses")
    plt.xlabel("Month")
    plt.ylabel("Total Expenses")

    # I rotate the month labels to make them easier to read.
    plt.xticks(rotation=45)

    # I adjust the chart layout.
    plt.tight_layout()

    # I display the chart.
    plt.show()
