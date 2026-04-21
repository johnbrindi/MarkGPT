filename = 'model_resnet50_epoch_10_acc_0.934.pt'

# Split the string by underscores
parts = filename.split('_')

# Extract components based on their position (index)
architecture = parts[1]           
epoch = int(parts[3])             

# For accuracy, we need to remove the '.pt' extension first
accuracy_str = parts[5].replace('.pt', '')
accuracy = float(accuracy_str)    

print(f"Architecture: {architecture}")
print(f"Epoch: {epoch}")
print(f"Accuracy: {accuracy}")
