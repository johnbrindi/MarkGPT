# the name of the dataset use for the experiment

dataset_name = "SET-10"

# The number of individual sample in the training set
training_samples = 19000

# The accuracy of the model
model_accuracy = 0.953

# status flag to check if the model has finished training

is_training_complete = True


# print the values and their types
print("Dataset Name:", dataset_name, "Type:", type(dataset_name))
print("Training Samples:", training_samples, "Type:", type(training_samples))
print("Model Accuracy:", model_accuracy, "Type:", type(model_accuracy))
print("Is Training Complete:", is_training_complete, "Type:", type(is_training_complete))