import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from data_loader import load_noisy_mnist

class_names = [str(i) for i in range(10)]

(x_train_noisy, x_train_clean, _), (x_test_noisy, x_test_clean, y_test) = load_noisy_mnist()

autoencoder = load_model("mnist_autoencoder")
classifier = load_model("mnist_classifier")

# Predict on a random noisy image
index = np.random.randint(0, len(x_test_noisy))
noisy_image = x_test_noisy[index].reshape(1,28,28,1)
denoised_image = autoencoder.predict(noisy_image)
pred_label = classifier.predict(denoised_image)
predicted_class = class_names[np.argmax(pred_label)]

plt.subplot(1,2,1)
plt.title("Noisy Input")
plt.imshow(noisy_image.reshape(28,28), cmap='gray')
plt.subplot(1,2,2)
plt.title(f"Denoised + Predicted: {predicted_class}")
plt.imshow(denoised_image.reshape(28,28), cmap='gray')
plt.show()

