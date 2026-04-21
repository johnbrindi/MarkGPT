# Create the list of features
features = ['age', 'income', 'education', 'credit_score', 'loan_amount']

# Use enumerate with start=1 to match the requested formatting
for index, name in enumerate(features, start=1):
    print(f"{index}. {name}")
