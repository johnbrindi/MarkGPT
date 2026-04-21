# Initial variables
model_name = "ResNet50"
dataset = "CIFAR-10"
train_acc = 0.9430
val_acc = 0.9120

#  printing the summary line using an f-string

print(f"Model: {model_name} | Dataset: {dataset} | Train Acc: {train_acc:.2%} | Val Acc: {val_acc:.2%}")


# Modifeied the string: uppercase the model name and swap the dataset
print(f"Model: {model_name.upper()} | Dataset: ImageNet | Train Acc: {train_acc:.2%} | Val Acc: {val_acc:.2%}")

