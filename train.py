# Step 4: Load EfficientNetB3 Model (Fixed)
from torchvision.models import EfficientNet_B3_Weights

def get_efficientnetb3():
    model = models.efficientnet_b3(weights=EfficientNet_B3_Weights.DEFAULT)  # Fixed pretrained weights
    in_features = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(in_features, len(dataset.classes))  # Adjust output layer for plant classes
    return model

# Step 5: Train the model
def train_model(model, criterion, optimizer, num_epochs=10):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    best_accuracy = 0.0

    for epoch in range(num_epochs):
        model.train()
        running_loss = 0.0
        correct, total = 0, 0

        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item()
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

        accuracy = 100 * correct / total
        print(f"Epoch {epoch+1}/{num_epochs}, Loss: {running_loss:.4f}, Accuracy: {accuracy:.2f}%")

        # Save best model
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            torch.save(model.state_dict(), "best_efficientnetb3.pth")
            print("✅ Best model saved!")

# Step 6: Test the model
def test_model(model):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    model.eval()

    correct, total = 0, 0
    with torch.no_grad():
        for inputs, labels in test_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    accuracy = 100 * correct / total
    print(f"🔥 Test Accuracy: {accuracy:.2f}%")

# Step 7: Run the training and testing
model = get_efficientnetb3()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.0001)

train_model(model, criterion, optimizer, num_epochs=10)
test_model(model)
