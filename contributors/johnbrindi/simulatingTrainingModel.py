val_losses = [0.45, 0.38, 0.34, 0.34, 0.34, 0.34, 0.33]
patience = 3
wait = 0
best_loss = float('inf')  # Start with infinity so the first loss is always "better"
epoch = 0

while epoch < len(val_losses):
    current_loss = val_losses[epoch]
    
    if current_loss < best_loss:
        best_loss = current_loss
        wait = 0  # Reset counter because we found an improvement
    else:
        wait += 1 # No improvement, increment the patience counter
    
    if wait >= patience:
        print(f"Early stopping triggered at epoch {epoch}")
        break
        
    epoch += 1
