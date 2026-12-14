"""
mkdir customer_prediction
cd customer_prediction
pip install numpy fastapi uvicorn
"""

#Check GPU availability
import torch

print(torch.cuda.is_available())
print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")


import sys
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from fastapi import FastAPI
from pydantic import BaseModel

# ------------------------------------------------
# 1. Select GPU or CPU
# ------------------------------------------------

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print("Training device:", device)


# ------------------------------------------------
# 2. Generate synthetic customer dataset
# ------------------------------------------------

def generate_data():

    np.random.seed(42)

    n = 2000

    age = np.random.randint(18, 65, n)
    income = np.random.randint(20000, 120000, n)
    visits = np.random.randint(0, 30, n)
    previous = np.random.randint(0, 15, n)

    # Create purchase probability
    score = (
        -3
        + (income / 30000)
        + (visits * 0.12)
        + (previous * 0.20)
        + (age * 0.015)
    )

    probability = 1 / (1 + np.exp(-score))

    target = np.random.binomial(1, probability)

    X = np.column_stack([
        age, income, visits, previous
    ]).astype(np.float32)

    y = target.astype(np.float32)

    return X, y


# ------------------------------------------------
# 3. Define neural network
# ------------------------------------------------

class CustomerModel(nn.Module):

    def __init__(self):

        super().__init__()

        self.network = nn.Sequential(

            nn.Linear(4, 16),
            nn.ReLU(),

            nn.Linear(16, 8),
            nn.ReLU(),

            nn.Linear(8, 1)
        )

    def forward(self, x):

        return self.network(x)


# ------------------------------------------------
# 4. Train model
# ------------------------------------------------

def train_model():

    X, y = generate_data()

    # Convert NumPy arrays into PyTorch tensors
    X = torch.tensor(X)
    y = torch.tensor(y).view(-1, 1)

    # Split training and testing data
    torch.manual_seed(42)

    indices = torch.randperm(len(X))

    train_indices = indices[:1600]
    test_indices = indices[1600:]

    X_train = X[train_indices]
    y_train = y[train_indices]

    X_test = X[test_indices]
    y_test = y[test_indices]

    # Normalize features using training data only
    mean = X_train.mean(dim=0)
    std = X_train.std(dim=0).clamp(min=1e-6)

    X_train = (X_train - mean) / std
    X_test = (X_test - mean) / std

    # Move data to GPU
    X_train = X_train.to(device)
    y_train = y_train.to(device)

    X_test = X_test.to(device)
    y_test = y_test.to(device)

    # Create DataLoader
    dataset = TensorDataset(X_train, y_train)

    loader = DataLoader(
        dataset,
        batch_size=32,
        shuffle=True
    )

    # Initialize model
    model = CustomerModel().to(device)

    # Loss and optimizer
    criterion = nn.BCEWithLogitsLoss()

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=0.001
    )

    # Training loop
    for epoch in range(100):

        model.train()

        total_loss = 0

        for features, labels in loader:

            optimizer.zero_grad()

            outputs = model(features)

            loss = criterion(outputs, labels)

            loss.backward()

            optimizer.step()

            total_loss += loss.item()

        if (epoch + 1) % 20 == 0:

            print(
                f"Epoch {epoch+1}/100, "
                f"Loss: {total_loss / len(loader):.4f}"
            )

    # Evaluate model
    model.eval()

    with torch.no_grad():

        predictions = torch.sigmoid(model(X_test))

        predicted_labels = (predictions >= 0.5).float()

        accuracy = (
            (predicted_labels == y_test).float().mean()
        )

    print("Test Accuracy:", round(accuracy.item() * 100, 2), "%")

    # Save model and preprocessing information
    torch.save(
        {
            "model_state_dict": model.state_dict(),
            "mean": mean,
            "std": std
        },
        "customer_model.pth"
    )

    print("Model saved successfully!")


# ------------------------------------------------
# 5. Load trained model for deployment
# ------------------------------------------------

app = FastAPI(title="Customer Purchase Prediction API")

model = None
mean = None
std = None
inference_device = device


@app.on_event("startup")
def load_model():

    global model, mean, std

    checkpoint = torch.load(
        "customer_model.pth",
        map_location="cpu",
        weights_only=True
    )

    model = CustomerModel()

    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    model = model.to(inference_device)

    model.eval()

    mean = checkpoint["mean"].to(inference_device)
    std = checkpoint["std"].to(inference_device)

    print("Model loaded successfully!")


# ------------------------------------------------
# 6. Define API request structure
# ------------------------------------------------

class CustomerInput(BaseModel):

    age: int
    annual_income: float
    website_visits: int
    previous_purchases: int


# ------------------------------------------------
# 7. Prediction API
# ------------------------------------------------

@app.post("/predict")
def predict(data: CustomerInput):

    features = torch.tensor(
        [[
            data.age,
            data.annual_income,
            data.website_visits,
            data.previous_purchases
        ]],
        dtype=torch.float32,
        device=inference_device
    )

    # Apply same normalization as training
    features = (features - mean) / std

    with torch.no_grad():

        output = model(features)

        probability = torch.sigmoid(output).item()

    prediction = (
        "Likely to purchase"
        if probability >= 0.5
        else "Unlikely to purchase"
    )

    return {
        "purchase_prediction": prediction,
        "purchase_probability": round(probability, 4)
    }


# ------------------------------------------------
# 8. Run training from command line
# ------------------------------------------------

if __name__ == "__main__":

    if len(sys.argv) > 1 and sys.argv[1] == "train":

        train_model()




from kfp import dsl
from kfp import compiler

# Component 1: Data preparation
@dsl.component
def prepare_data() -> str:
    print("Preparing customer data")
    return "customer_data.csv"

# Component 2: Model training
@dsl.component
def train_model(data_path: str) -> str:
    print(f"Training model using {data_path}")
    return "model.pkl"

# Define pipeline
@dsl.pipeline(
    name="Customer Churn Pipeline"
)
def churn_pipeline():
data = prepare_data()
model = train_model(
        data_path=data.output
    )
# Compile pipeline
compiler.Compiler().compile(
    pipeline_func=churn_pipeline,
    package_path="churn_pipeline.yaml"
)
