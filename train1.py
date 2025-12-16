import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader
import os

# Step 1: Define dataset path
data_dir = r"E:\pdl1\store\PlantVillage"  # Change this to your dataset path

# Step 2: Define image transformations (Resizing, Normalization, Augmentation)
transform = transforms.Compose([
    transforms.Resize((300, 300)),   # Resize images to 300x300 for EfficientNetB3
    transforms.ToTensor(),           # Convert images to PyTorch tensors
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),  # Normalize for pre-trained models
])

# Step 3: Load dataset
dataset = datasets.ImageFolder(root=data_dir, transform=transform)
train_size = int(0.8 * len(dataset))  # 80% training
test_size = len(dataset) - train_size  # 20% testing
train_dataset, test_dataset = torch.utils.data.random_split(dataset, [train_size, test_size])

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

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
