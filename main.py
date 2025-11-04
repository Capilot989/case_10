import analyze_finance
import budget_planning
import classify_transactions
import file_import
import ru_local as RU


def print_report(
    basic_stats: dict,
    cat_stats: dict,
    budget: dict,
    transactions: list,
    historical_analysis: dict
) -> None:
    """
    Print a comprehensive financial report.

    Args:
        basic_stats (dict): Basic financial statistics including income, expenses, balance
        cat_stats (dict): Category-wise spending statistics
        budget (dict): Budget planning data for different categories
        transactions (list): List of all transactions
        historical_analysis (dict): Historical spending analysis by time period

    Returns:
        None: This function only prints the report to console
    """
    print('\n' * 30)
    print(RU.FINANCIAL_REPORT)
    print('\n')

    print(RU.MAIN_TAGS)
    print('-' * 60)
    print(f'💵 {RU.INCOME}:    {basic_stats.get(RU.TOTAL_INCOME):.2f} {RU.RUB}')
    print(f'💸 {RU.EXPENSES}:    {basic_stats.get(RU.TOTAL_EXPENSE):.2f} {RU.RUB}')
    print(f'⚖️ {RU.BALANCE}:     {basic_stats.get(RU.BALANCE):.2f} {RU.RUB}')
    print(f'📈 {RU.NUMB_OF_TRASACTIONS}:  {basic_stats.get(RU.TRANSACTION_COUNT)}')
    print('\n')

    print(RU.SPENDINGS_BY_CAT)
    print('-' * 60)

    for category, descr in cat_stats.items():
        amount = descr.get(RU.SUM)
        percentage = descr.get(RU.EXPENSE_PERCENT)
        count = descr.get(RU.COUNT)
        print(f'{category}: {amount:.2f} {RU.RUB}  ({percentage:.2f}%) {count}')

    print(f'\n🎯 {RU.PLANNED_BUDGET}:')
    print('-' * 60)
    spending_analysis = budget_planning.analyze_historical_spending(transactions)
    budget_compare = budget_planning.compare_budget_vs_actual(budget, transactions)

    for category, planned in budget.items():
        if category == RU.SAVINGS:
            print(f'💰 {RU.SAVINGS}: {planned} {RU.RUB}')
        else:
            hist = spending_analysis.get(category).get('avg_monthly')
            if hist > 0:
                change = ((planned - hist) / hist) * 100
                trend = f'📉 {RU.DECRISE}' if change < 0 else f'📈 {RU.INCREASE}'
                print(
                    f' {category} {planned} {RU.RUB} '
                    f'({trend} {RU.ON} {abs(change):.0f} %)'
                )
            else:
                print(f' {category} {planned:.0f} {RU.RUB}')

    print(f'\n💡 {RU.RECOMENDS}:')
    print('-' * 60)
    exceeded = [
        cat for cat, data in budget_compare.items()
        if data.get(RU.STATUS) == RU.OVER_BUDGET
    ]
    if exceeded:
        print(f'⚠️ {RU.REDUCE_RECOMENDS}: {", ".join(exceeded)}')
    else:
        print(f'✅ {RU.BALANCE_RECOMENDS}')

    monthly_income = basic_stats.get(RU.TOTAL_INCOME)
    if monthly_income > 0:
        savings_goal = monthly_income * 0.1
        print(f'🎯 {RU.SAVING_GOAL}: {savings_goal:.0f} {RU.RUB_IN_MON}')
        print('-' * 60)

    print(f'\n📅 {RU.MONTHS_ANALYSE}:')
    print('-' * 60)
    for month, data in list(historical_analysis.items())[-3:]:
        print(
            f'📆 {month}: {RU.INCOME}: {data[RU.INCOME]:.2f} {RU.RUB} '
            f'{RU.EXPENSES}: {data[RU.EXPENSES]:.2f} {RU.RUB}'
        )


def main() -> None:
    """
    Main function to execute the financial reporting workflow.

    This function coordinates the entire process from file import to report generation,
    including data categorization, statistical analysis, and budget planning.
    """
    filename = input(RU.ENTER_FILENAME)
    transactions = file_import.import_financial_data(filename)

    cat_transactions = classify_transactions.categorize_all_transactions(transactions)

    basic_stats = analyze_finance.calculate_basic_stats(cat_transactions)
    cat_stats = analyze_finance.calculate_by_category(cat_transactions)
    historical_analysis = analyze_finance.analyze_by_time(cat_transactions)

    historical_spendings = budget_planning.analyze_historical_spending(cat_transactions)
    budget = budget_planning.create_budget_template(historical_spendings, cat_transactions)

    print_report(
        basic_stats,
        cat_stats,
        budget,
        transactions,
        historical_analysis
    )


if __name__ == '__main__':
    main()