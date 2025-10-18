import tensorflow as tf
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.utils import to_categorical
import numpy as np

try:
    from sklearn.metrics import confusion_matrix, classification_report
    import matplotlib.pyplot as plt
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False

# Load and preprocess data
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0
y_train_cat = to_categorical(y_train)
y_test_cat = to_categorical(y_test)

# Build model
model = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation='relu'),
    Dense(10, activation='softmax')
])

# Compile and train
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(x_train, y_train_cat, epochs=5, validation_data=(x_test, y_test_cat))

# Evaluate
loss, acc = model.evaluate(x_test, y_test_cat)
print(f"\n✅ Test Accuracy: {acc:.4f}")

# Optional: Confusion matrix and report
if SKLEARN_AVAILABLE:
    y_pred = model.predict(x_test)
    y_pred_labels = np.argmax(y_pred, axis=1)
    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred_labels))

    print("\n🔢 Confusion Matrix:")
    cm = confusion_matrix(y_test, y_pred_labels)
    plt.figure(figsize=(10, 8))
    plt.imshow(cm, cmap='Blues')
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.colorbar()
    plt.show()
else:
    print("\n⚠️ scikit-learn not installed. Skipping confusion matrix and report.")
