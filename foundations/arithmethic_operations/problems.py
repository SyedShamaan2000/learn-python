from math import sqrt
# Arithmetic Operations in Python

def round_number(a, digits=0):
    """Return a rounded to the specified number of digits."""
    return round(a, digits)

def clamp(value, min_value, max_value):
    """Return value clamped between min_value and max_value."""
    return max(min_value, min(value, max_value))

def percentage(part, whole):
    """Return the percentage of part over whole. Raises ValueError if whole is zero."""
    if whole == 0:
        raise ValueError("Whole cannot be zero when calculating percentage.")
    return (part / whole) * 100

def to_integer(a):
    """Convert a to an integer."""
    return int(a)

def to_float(a):
    """Convert a to a float."""
    return float(a)

def to_complex(a, b=0):
    """Convert a and b to a complex number."""
    return complex(a, b)

def sum_of_squares(a, b):
    """Return the sum of squares of a and b."""
    return a * a + b * b

def difference_of_squares(a, b):
    """Return the difference of squares of a and b."""
    return a * a - b * b

def product_of_squares(a, b):
    """Return the product of squares of a and b."""
    return (a * a) * (b * b)

def quotient_of_squares(a, b):
    """Return the quotient of squares of a and b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return (a * a) / (b * b)

def mean(numbers):
    """Return the mean of a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    return sum(numbers) / len(numbers)

def median(numbers):
    """Return the median of a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    else:
        return sorted_numbers[mid]
    
def mode(numbers):
    """Return the mode of a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    frequency = {}
    for number in numbers:
        frequency[number] = frequency.get(number, 0) + 1
    max_count = max(frequency.values())
    modes = [key for key, count in frequency.items() if count == max_count]
    if len(modes) == 1:
        return modes[0]
    return modes  # Return all modes if there's a tie

def variance(numbers):
    """Return the variance of a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    mean_value = mean(numbers)
    return sum((x - mean_value) ** 2 for x in numbers) / len(numbers)

def standard_deviation(numbers):
    """Return the standard deviation of a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    return sqrt(variance(numbers))

def z_score(value, numbers):
    """Return the z-score of a value in a list of numbers. Raises ValueError if the list is empty."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    mean_value = mean(numbers)
    std_dev = standard_deviation(numbers)
    if std_dev == 0:
        raise ValueError("Standard deviation is zero, z-score is undefined.")
    return (value - mean_value) / std_dev

def linear_interpolation(x0, y0, x1, y1, x):
    """Return the linear interpolation of y at x given points (x0, y0) and (x1, y1)."""
    if x1 - x0 == 0:
        raise ValueError("x0 and x1 cannot be the same value.")
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def weighted_average(values, weights):
    """Return the weighted average of a list of values with corresponding weights. Raises ValueError if lengths do not match or weights sum to zero."""
    if len(values) != len(weights):
        raise ValueError("Values and weights must have the same length.")
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("Sum of weights cannot be zero.")
    return sum(v * w for v, w in zip(values, weights)) / total_weight

def harmonic_mean(numbers):
    """Return the harmonic mean of a list of numbers. Raises ValueError if the list is empty or contains zero."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    if any(n == 0 for n in numbers):
        raise ValueError("Cannot compute harmonic mean with zero values.")
    n = len(numbers)
    return n / sum(1 / x for x in numbers)

def geometric_mean(numbers):
    """Return the geometric mean of a list of numbers. Raises ValueError if the list is empty or contains negative numbers."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    product = 1
    for n in numbers:
        if n < 0:
            raise ValueError("Cannot compute geometric mean with negative values.")
        product *= n
    return product ** (1 / len(numbers))

def percentile(numbers, percent):
    """Return the percentile of a list of numbers. Raises ValueError if the list is empty or percent is out of range."""
    if not numbers:
        raise ValueError("The list of numbers cannot be empty.")
    if not (0 <= percent <= 100):
        raise ValueError("Percent must be between 0 and 100.")
    sorted_numbers = sorted(numbers)
    k = (len(sorted_numbers) - 1) * (percent / 100)
    f = int(k)
    c = k - f
    if f + 1 < len(sorted_numbers):
        return sorted_numbers[f] + (sorted_numbers[f + 1] - sorted_numbers[f]) * c
    else:
        return sorted_numbers[f]
    
def covariance(x, y):
    """Return the covariance between two lists of numbers. Raises ValueError if lists are empty or of different lengths."""
    if not x or not y:
        raise ValueError("Input lists cannot be empty.")
    if len(x) != len(y):
        raise ValueError("Input lists must have the same length.")
    mean_x = mean(x)
    mean_y = mean(y)
    return sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y)) / len(x)

def correlation_coefficient(x, y):
    """Return the correlation coefficient between two lists of numbers. Raises ValueError if lists are empty or of different lengths."""
    if not x or not y:
        raise ValueError("Input lists cannot be empty.")
    if len(x) != len(y):
        raise ValueError("Input lists must have the same length.")
    std_dev_x = standard_deviation(x)
    std_dev_y = standard_deviation(y)
    if std_dev_x == 0 or std_dev_y == 0:
        raise ValueError("Standard deviation of input lists cannot be zero.")
    return covariance(x, y) / (std_dev_x * std_dev_y)

def linear_regression(x, y):
    """Return the slope and intercept of the linear regression line for two lists of numbers. Raises ValueError if lists are empty or of different lengths."""
    if not x or not y:
        raise ValueError("Input lists cannot be empty.")
    if len(x) != len(y):
        raise ValueError("Input lists must have the same length.")
    n = len(x)
    mean_x = mean(x)
    mean_y = mean(y)
    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    denominator = sum((x[i] - mean_x) ** 2 for i in range(n))
    if denominator == 0:
        raise ValueError("Denominator in slope calculation cannot be zero.")
    slope = numerator / denominator
    intercept = mean_y - slope * mean_x
    return slope, intercept

def quadratic_formula(a, b, c):
    """Return the two solutions of the quadratic equation ax^2 + bx + c = 0. Raises ValueError if a is zero or if there are no real solutions."""
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in a quadratic equation.")
    discriminant = b ** 2 - 4 * a * c
    if discriminant < 0:
        raise ValueError("No real solutions exist for the given coefficients.")
    root1 = (-b + sqrt(discriminant)) / (2 * a)
    root2 = (-b - sqrt(discriminant)) / (2 * a)
    return root1, root2

def pythagorean_theorem(a, b):
    """Return the length of the hypotenuse of a right triangle given sides a and b."""
    return sqrt(a * a + b * b)

def arithmetic_progression(n, a1, d):
    """Return the nth term of an arithmetic progression."""
    return a1 + (n - 1) * d

def geometric_progression(n, a1, r):
    """Return the nth term of a geometric progression."""
    return a1 * (r ** (n - 1))

def sum_of_arithmetic_progression(n, a1, d):
    """Return the sum of the first n terms of an arithmetic progression."""
    return n / 2 * (2 * a1 + (n - 1) * d)

def sum_of_geometric_progression(n, a1, r):
    """Return the sum of the first n terms of a geometric progression."""
    if r == 1:
        return n * a1
    return a1 * (1 - r ** n) / (1 - r)

def compound_interest(principal, rate, times_compounded, years):
    """Return the amount after compound interest."""
    return principal * (1 + rate / times_compounded) ** (times_compounded * years)

def simple_interest(principal, rate, years):
    """Return the amount after simple interest."""
    return principal * (1 + rate * years)

def future_value_annuity(payment, rate, periods):
    """Return the future value of an annuity."""
    if rate == 0:
        return payment * periods
    return payment * (((1 + rate) ** periods - 1) / rate)

def present_value_annuity(payment, rate, periods):
    """Return the present value of an annuity."""
    if rate == 0:
        return payment * periods
    return payment * (1 - (1 + rate) ** -periods) / rate

def depreciation_straight_line(cost, salvage, life, year):
    """Return the book value of an asset using straight-line depreciation."""
    annual_depreciation = (cost - salvage) / life
    return cost - annual_depreciation * year

def depreciation_double_declining(cost, salvage, life, year):
    """Return the book value of an asset using double declining balance depreciation."""
    book_value = cost
    rate = 2 / life
    for _ in range(year):
        depreciation = book_value * rate
        book_value -= depreciation
        if book_value < salvage:
            book_value = salvage
            break
    return book_value

def break_even_point(fixed_costs, variable_costs_per_unit, price_per_unit):
    """Return the break-even point in units."""
    if price_per_unit <= variable_costs_per_unit:
        raise ValueError("Price per unit must be greater than variable costs per unit to break even.")
    return fixed_costs / (price_per_unit - variable_costs_per_unit)


def margin_of_safety(sales, break_even_sales):
    """Return the margin of safety."""
    return sales - break_even_sales

def profit_margin(revenue, cost):
    """Return the profit margin as a percentage."""
    if revenue == 0:
        raise ValueError("Revenue cannot be zero when calculating profit margin.")
    profit = revenue - cost
    return (profit / revenue) * 100

def return_on_investment(gain_from_investment, cost_of_investment):
    """Return the return on investment as a percentage."""
    if cost_of_investment == 0:
        raise ValueError("Cost of investment cannot be zero when calculating ROI.")
    roi = (gain_from_investment - cost_of_investment) / cost_of_investment
    return roi * 100

def break_even_sales(fixed_costs, variable_costs_per_unit, price_per_unit):
    """Return the break-even sales in dollars."""
    bep_units = break_even_point(fixed_costs, variable_costs_per_unit, price_per_unit)
    return bep_units * price_per_unit

def contribution_margin(price_per_unit, variable_costs_per_unit):
    """Return the contribution margin per unit."""
    return price_per_unit - variable_costs_per_unit

def economic_order_quantity(demand, setup_cost, holding_cost):
    """Return the economic order quantity."""
    if holding_cost == 0:
        raise ValueError("Holding cost cannot be zero when calculating EOQ.")
    return ((2 * demand * setup_cost) / holding_cost) ** 0.5

def safety_stock(lead_time, demand_variability, service_level_factor):
    """Return the safety stock."""
    return service_level_factor * demand_variability * (lead_time ** 0.5)

def reorder_point(average_demand, lead_time, safety_stock):
    """Return the reorder point."""
    return (average_demand * lead_time) + safety_stock

def inventory_turnover(cost_of_goods_sold, average_inventory):
    """Return the inventory turnover ratio."""
    if average_inventory == 0:
        raise ValueError("Average inventory cannot be zero when calculating inventory turnover.")
    return cost_of_goods_sold / average_inventory

def days_sales_in_inventory(average_inventory, cost_of_goods_sold):
    """Return the days sales in inventory."""
    if cost_of_goods_sold == 0:
        raise ValueError("Cost of goods sold cannot be zero when calculating days sales in inventory.")
    turnover = inventory_turnover(cost_of_goods_sold, average_inventory)
    return 365 / turnover

def working_capital(current_assets, current_liabilities):
    """Return the working capital."""
    return current_assets - current_liabilities

def debt_to_equity_ratio(total_liabilities, total_equity):
    """Return the debt to equity ratio."""
    if total_equity == 0:
        raise ValueError("Total equity cannot be zero when calculating debt to equity ratio.")
    return total_liabilities / total_equity

def current_ratio(current_assets, current_liabilities):
    """Return the current ratio."""
    if current_liabilities == 0:
        raise ValueError("Current liabilities cannot be zero when calculating current ratio.")
    return current_assets / current_liabilities

def quick_ratio(current_assets, inventory, current_liabilities):
    """Return the quick ratio."""
    if current_liabilities == 0:
        raise ValueError("Current liabilities cannot be zero when calculating quick ratio.")
    return (current_assets - inventory) / current_liabilities

def cash_ratio(cash_and_equivalents, current_liabilities):
    """Return the cash ratio."""
    if current_liabilities == 0:
        raise ValueError("Current liabilities cannot be zero when calculating cash ratio.")
    return cash_and_equivalents / current_liabilities

def operating_cycle(days_inventory, days_receivables):
    """Return the operating cycle."""
    return days_inventory + days_receivables

def cash_conversion_cycle(operating_cycle, days_payables):
    """Return the cash conversion cycle."""
    return operating_cycle - days_payables

def break_even_analysis(fixed_costs, variable_costs_per_unit, price_per_unit, sales):
    """Return the break-even point and profit/loss at given sales."""
    bep_units = break_even_point(fixed_costs, variable_costs_per_unit, price_per_unit)
    bep_sales = bep_units * price_per_unit
    total_revenue = sales * price_per_unit
    total_costs = fixed_costs + (variable_costs_per_unit * sales)
    profit_loss = total_revenue - total_costs
    return bep_units, bep_sales, profit_loss

def amortization_schedule(principal, annual_rate, years, payments_per_year):
    """Return the amortization schedule as a list of tuples (payment_number, principal_payment, interest_payment, remaining_balance)."""
    monthly_rate = annual_rate / payments_per_year
    total_payments = years * payments_per_year
    payment = principal * (monthly_rate * (1 + monthly_rate) ** total_payments) / ((1 + monthly_rate) ** total_payments - 1)
    
    schedule = []
    remaining_balance = principal
    
    for payment_number in range(1, total_payments + 1):
        interest_payment = remaining_balance * monthly_rate
        principal_payment = payment - interest_payment
        remaining_balance -= principal_payment
        schedule.append((payment_number, principal_payment, interest_payment, max(remaining_balance, 0)))
    
    return schedule

def net_present_value(cash_flows, discount_rate):
    """Return the net present value of a series of cash flows."""
    npv = 0
    for t, cash_flow in enumerate(cash_flows):
        npv += cash_flow / ((1 + discount_rate) ** t)
    return npv

def internal_rate_of_return(cash_flows, guess=0.1, max_iterations=1000, tolerance=1e-6):
    """Return the internal rate of return for a series of cash flows."""
    rate = guess
    for _ in range(max_iterations):
        npv = sum(cash_flow / ((1 + rate) ** t) for t, cash_flow in enumerate(cash_flows))
        derivative = sum(-t * cash_flow / ((1 + rate) ** (t + 1)) for t, cash_flow in enumerate(cash_flows))
        if derivative == 0:
            break
        new_rate = rate - npv / derivative
        if abs(new_rate - rate) < tolerance:
            return new_rate
        rate = new_rate
    raise ValueError("IRR calculation did not converge.")

def payback_period(initial_investment, cash_flows):
    """Return the payback period for an investment."""
    cumulative_cash_flow = 0
    for period, cash_flow in enumerate(cash_flows):
        cumulative_cash_flow += cash_flow
        if cumulative_cash_flow >= initial_investment:
            return period + 1  # +1 to account for zero-based index
    return float('inf')  # Investment is never paid back

def break_even_analysis_extended(fixed_costs, variable_costs_per_unit, price_per_unit, sales):
    """Return the break-even point, profit/loss at given sales, and margin of safety."""
    bep_units = break_even_point(fixed_costs, variable_costs_per_unit, price_per_unit)
    bep_sales = bep_units * price_per_unit
    total_revenue = sales * price_per_unit
    total_costs = fixed_costs + (variable_costs_per_unit * sales)
    profit_loss = total_revenue - total_costs
    margin_safety = margin_of_safety(sales, bep_units)
    return bep_units, bep_sales, profit_loss, margin_safety

def effective_annual_rate(nominal_rate, compounding_periods):
    """Return the effective annual rate given a nominal rate and number of compounding periods per year."""
    return (1 + nominal_rate / compounding_periods) ** compounding_periods - 1

def present_value_lump_sum(future_value, rate, periods):
    """Return the present value of a lump sum."""
    return future_value / ((1 + rate) ** periods)

def future_value_lump_sum(present_value, rate, periods):
    """Return the future value of a lump sum."""
    return present_value * ((1 + rate) ** periods)

def depreciation_units_of_production(cost, salvage, total_units, units_produced):
    """Return the book value of an asset using units of production depreciation."""
    depreciation_per_unit = (cost - salvage) / total_units
    depreciation_expense = depreciation_per_unit * units_produced
    return cost - depreciation_expense

def break_even_analysis_detailed(fixed_costs, variable_costs_per_unit, price_per_unit, sales):
    """Return detailed break-even analysis including break-even point, profit/loss, margin of safety, and contribution margin."""
    bep_units = break_even_point(fixed_costs, variable_costs_per_unit, price_per_unit)
    bep_sales = bep_units * price_per_unit
    total_revenue = sales * price_per_unit
    total_costs = fixed_costs + (variable_costs_per_unit * sales)
    profit_loss = total_revenue - total_costs
    margin_safety = margin_of_safety(sales, bep_units)
    contrib_margin = contribution_margin(price_per_unit, variable_costs_per_unit)
    return {
        "break_even_units": bep_units,
        "break_even_sales": bep_sales,
        "profit_loss": profit_loss,
        "margin_of_safety": margin_safety,
        "contribution_margin": contrib_margin
    }

def net_working_capital(current_assets, current_liabilities):
    """Return the net working capital."""
    return current_assets - current_liabilities

def operating_income(revenue, operating_expenses):
    """Return the operating income."""
    return revenue - operating_expenses

def gross_profit(revenue, cost_of_goods_sold):
    """Return the gross profit."""
    return revenue - cost_of_goods_sold

def earnings_before_interest_and_taxes(revenue, operating_expenses):
    """Return the earnings before interest and taxes (EBIT)."""
    return revenue - operating_expenses

def earnings_before_taxes(ebit, interest_expense):
    """Return the earnings before taxes (EBT)."""
    return ebit - interest_expense

def net_income(ebt, taxes):
    """Return the net income."""
    return ebt - taxes

def dividend_payout_ratio(dividends, net_income):
    """Return the dividend payout ratio."""
    if net_income == 0:
        raise ValueError("Net income cannot be zero when calculating dividend payout ratio.")
    return dividends / net_income

def retention_ratio(net_income, dividends):
    """Return the retention ratio."""
    if net_income == 0:
        raise ValueError("Net income cannot be zero when calculating retention ratio.")
    return (net_income - dividends) / net_income

def price_earnings_ratio(market_price_per_share, earnings_per_share):
    """Return the price-earnings ratio."""
    if earnings_per_share == 0:
        raise ValueError("Earnings per share cannot be zero when calculating P/E ratio.")
    return market_price_per_share / earnings_per_share

def earnings_per_share(net_income, outstanding_shares):
    """Return the earnings per share."""
    if outstanding_shares == 0:
        raise ValueError("Outstanding shares cannot be zero when calculating EPS.")
    return net_income / outstanding_shares


def book_value_per_share(total_equity, outstanding_shares):
    """Return the book value per share."""
    if outstanding_shares == 0:
        raise ValueError("Outstanding shares cannot be zero when calculating book value per share.")
    return total_equity / outstanding_shares

def dividend_yield(annual_dividend_per_share, market_price_per_share):
    """Return the dividend yield."""
    if market_price_per_share == 0:
        raise ValueError("Market price per share cannot be zero when calculating dividend yield.")
    return annual_dividend_per_share / market_price_per_share

def working_capital_ratio(current_assets, current_liabilities):
    """Return the working capital ratio."""
    if current_liabilities == 0:
        raise ValueError("Current liabilities cannot be zero when calculating working capital ratio.")
    return current_assets / current_liabilities

def cash_flow_from_operations(net_income, adjustments, changes_in_working_capital):
    """Return the cash flow from operations."""
    return net_income + adjustments + changes_in_working_capital

def free_cash_flow(cash_flow_from_operations, capital_expenditures):
    """Return the free cash flow."""
    return cash_flow_from_operations - capital_expenditures

def debt_service_coverage_ratio(operating_income, total_debt_service):
    """Return the debt service coverage ratio."""
    if total_debt_service == 0:
        raise ValueError("Total debt service cannot be zero when calculating DSCR.")
    return operating_income / total_debt_service

def interest_coverage_ratio(ebit, interest_expense):
    """Return the interest coverage ratio."""
    if interest_expense == 0:
        raise ValueError("Interest expense cannot be zero when calculating interest coverage ratio.")
    return ebit / interest_expense

def capital_asset_pricing_model(risk_free_rate, beta, market_return):
    """Return the expected return using the Capital Asset Pricing Model (CAPM)."""
    return risk_free_rate + beta * (market_return - risk_free_rate)

def weighted_average_cost_of_capital(equity, debt, cost_of_equity, cost_of_debt, tax_rate):
    """Return the weighted average cost of capital (WACC)."""
    total_value = equity + debt
    if total_value == 0:
        raise ValueError("Total value of equity and debt cannot be zero when calculating WACC.")
    weight_equity = equity / total_value
    weight_debt = debt / total_value
    after_tax_cost_of_debt = cost_of_debt * (1 - tax_rate)
    return (weight_equity * cost_of_equity) + (weight_debt * after_tax_cost_of_debt)

def dividend_discount_model(dividend_per_share, required_rate_of_return, growth_rate):
    """Return the intrinsic value of a stock using the Dividend Discount Model (DDM)."""
    if required_rate_of_return <= growth_rate:
        raise ValueError("Required rate of return must be greater than growth rate.")
    return dividend_per_share / (required_rate_of_return - growth_rate)

def bond_price(face_value, coupon_rate, market_rate, years_to_maturity, payments_per_year):
    """Return the price of a bond."""
    coupon_payment = face_value * coupon_rate / payments_per_year
    total_payments = years_to_maturity * payments_per_year
    discount_rate = market_rate / payments_per_year
    
    present_value_coupons = sum(coupon_payment / ((1 + discount_rate) ** t) for t in range(1, total_payments + 1))
    present_value_face_value = face_value / ((1 + discount_rate) ** total_payments)
    
    return present_value_coupons + present_value_face_value

def yield_to_maturity(face_value, coupon_rate, market_price, years_to_maturity, payments_per_year, guess=0.05, max_iterations=1000, tolerance=1e-6):
    """Return the yield to maturity of a bond."""
    coupon_payment = face_value * coupon_rate / payments_per_year
    total_payments = years_to_maturity * payments_per_year
    
    rate = guess
    for _ in range(max_iterations):
        price = sum(coupon_payment / ((1 + rate / payments_per_year) ** t) for t in range(1, total_payments + 1))
        price += face_value / ((1 + rate / payments_per_year) ** total_payments)
        
        derivative = sum(-t * coupon_payment / ((1 + rate / payments_per_year) ** (t + 1)) for t in range(1, total_payments + 1))
        derivative += -total_payments * face_value / ((1 + rate / payments_per_year) ** (total_payments + 1))
        
        if derivative == 0:
            break
        
        new_rate = rate - (price - market_price) / derivative
        if abs(new_rate - rate) < tolerance:
            return new_rate
        rate = new_rate
    
    raise ValueError("YTM calculation did not converge.")

def capital_gain_yield(purchase_price, selling_price):
    """Return the capital gain yield."""
    if purchase_price == 0:
        raise ValueError("Purchase price cannot be zero when calculating capital gain yield.")
    return (selling_price - purchase_price) / purchase_price

def total_return(dividends, capital_gains, initial_investment):
    """Return the total return on an investment."""
    if initial_investment == 0:
        raise ValueError("Initial investment cannot be zero when calculating total return.")
    return (dividends + capital_gains) / initial_investment

def adjusted_present_value(base_case_npv, financing_effects):
    """Return the adjusted present value (APV)."""
    return base_case_npv + financing_effects

def monte_carlo_simulation(initial_investment, mean_return, std_dev_return, periods, simulations):
    """Return the results of a Monte Carlo simulation for investment returns."""
    import random
    results = []
    for _ in range(simulations):
        value = initial_investment
        for _ in range(periods):
            annual_return = random.gauss(mean_return, std_dev_return)
            value *= (1 + annual_return)
        results.append(value)
    return results

def binomial_option_pricing(S, K, T, r, sigma, N, option_type='call'):
    """Return the option price using the binomial option pricing model."""
    import math

    dt = T / N
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp(r * dt) - d) / (u - d)

    # Initialize asset prices at maturity
    asset_prices = [S * (u ** j) * (d ** (N - j)) for j in range(N + 1)]

    # Initialize option values at maturity
    if option_type == 'call':
        option_values = [max(0, price - K) for price in asset_prices]
    else:
        option_values = [max(0, K - price) for price in asset_prices]

    # Backward induction to get option price at time 0
    for i in range(N - 1, -1, -1):
        option_values = [math.exp(-r * dt) * (p * option_values[j + 1] + (1 - p) * option_values[j]) for j in range(i + 1)]

    return option_values[0]