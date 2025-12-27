# Omoko Emmanuel Igbunuoghene
# BU24CYB1002
# COS 201
# Tax Calculation Program
# Cybersecurity

status = int(input("Enter filing status (0=Single, 1=Married Joint, 2=Married Separate, 3=Head of Household): "))
income = float(input("Enter your taxable income: "))

tax = 0.0
if status == 0:  # Single
    if income <= 8350:
        tax = income * 0.10
    elif income >= 8350 and income <= 33950:
        tax = income * 0.15
    elif income >= 33950 and income <= 82250:
        tax = income * 0.25
    elif income >= 82250 and income <= 171550:
        tax = income * 0.28
    elif income >= 171550 and income <= 372950:
        tax = income * 0.33
    elif income >= 372950:
        tax = income * 0.35

elif status == 1:  # Married Joint
    if income <= 16700:
        tax = income * 0.10
    elif income >= 16700 and income <= 67900:
        tax = income * 0.15
    elif income >= 67900 and income <= 137050:
        tax = income * 0.25
    elif income >= 137050 and income <= 208850:
        tax = income * 0.28
    elif income >= 208850 and income <= 372950:
        tax = income * 0.33
    elif income >= 372950:
        tax = income * 0.35

elif status == 2:  # Married Separate
    if income <= 8350:
        tax = income * 0.10
    elif income >= 8350 and income <= 33950:
        tax = income * 0.15
    elif income >= 33950 and income <= 68525:
        tax = income * 0.25
    elif income >= 68525 and income <= 104425:
        tax = income * 0.28
    elif income >= 104425 and income <= 186475:
        tax = income * 0.33
    elif income >= 186475:
        tax = income * 0.35

elif status == 3:  # Head of Household
    if income <= 11950:
        tax = income * 0.10
    elif income >= 11950 and income <= 45500:
        tax = income * 0.15
    elif income >= 45500 and income <= 117450:
        tax = income * 0.25
    elif income >= 117450 and income <= 190200:
        tax = income * 0.28
    elif income >= 190200 and income <= 372950:
        tax = income * 0.33
    elif income >= 372950:
        tax = income * 0.35

else:
    print("Please enter a valid filing status.")
    tax = 0.0

print("your total tax is: $", round(tax, 2))