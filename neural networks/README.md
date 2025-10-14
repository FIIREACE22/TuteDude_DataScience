# Neural Network Classifier for Letters A, B, and C

## Project Overview
This project implements a **feedforward neural network from scratch** using **NumPy** to classify synthetic 5x6 pixel images of letters **A, B, and C**. The network uses one hidden layer and the **sigmoid activation function**, trained via custom backpropagation.

---

## Dataset
No external dataset is required. The input images are **binary patterns (5x6)** for letters A, B, and C, represented as flattened 1D arrays.

---

## Methodology

1. **Data Preparation**:  
   - Each letter is converted into a 30-dimensional vector (5x6 grid flattened).  
   - Labels are represented as **one-hot vectors**.

2. **Network Architecture**:  
   - Input Layer: 30 neurons  
   - Hidden Layer: 10 neurons (tunable)  
   - Output Layer: 3 neurons (for A, B, C)  
   - Activation: Sigmoid

3. **Training**:  
   - Loss: Mean Squared Error (MSE)  
   - Optimization: Gradient Descent via manual backpropagation  
   - Epochs: 10,000 (can adjust)  
   - Learning Rate: 0.1

4. **Evaluation**:  
   - Tracks **loss** and **accuracy** across epochs  
   - Visualizes each input letter with predicted class

---

## Results

- Loss decreased steadily over epochs.  
- Accuracy reached 100% for training set after convergence.  
- The model correctly predicts letters A, B, and C based on the pixel patterns.

---

## How to Run

1. Open `neural_network_letters.ipynb` in **Jupyter Notebook**.  
2. Run all cells sequentially.  
3. The notebook will display:
   - Loss and accuracy plots  
   - Predicted letters with images

---

## Key Learnings

- Implemented a **neural network from scratch** without using ML libraries.  
- Practiced **matrix operations**, **forward/backward propagation**, and **gradient descent**.  
- Gained experience in **visualizing predictions** and **tracking model performance**.

---

## Optional Enhancements

- Increase hidden layer size or number of epochs for faster convergence.  
- Replace **sigmoid** with **ReLU** and **softmax** for output.  
- Expand dataset to include more letters.
