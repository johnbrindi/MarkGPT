def validate_sample(age, income, credit_score):
    if age < 0 or income < 0 or credit_score < 0:
        return 'Invalid: negative values not allowed'
    
    
    elif age < 18 or age > 100:
        return 'Invalid: age out of range'
    
    
    elif income > 1_000_000:
        return 'Flag: unusually high income — review'
    
    
    else:
        return 'Valid sample'



print(f"Test 1: {validate_sample(25, 50000, 750)}") 

# Test  Negative value
print(f"Test 2: {validate_sample(30, -100, 800)}") 

# Test Age out of range
print(f"Test 3: {validate_sample(15, 0, 600)}") 

# Test High income
print(f"Test 4: {validate_sample(45, 2000000, 700)}")
