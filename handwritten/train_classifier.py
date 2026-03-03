from data_loader import load_noisy_mnist
from classifier import build_classifier
from tensorflow.keras.models import load_model

# Load noisy + clean MNIST
(x_train_noisy, x_train_clean, y_train), (x_test_noisy, x_test_clean, y_test) = load_noisy_mnist()

# Load autoencoder and denoise images
autoencoder = load_model("mnist_autoencoder")
x_train_denoised = autoencoder.predict(x_train_noisy)
x_test_denoised = autoencoder.predict(x_test_noisy)

# Train classifier
classifier = build_classifier()
classifier.fit(
    x_train_denoised, y_train,
    epochs=10,
    batch_size=64,
    validation_data=(x_test_denoised, y_test)
)
classifier.save("mnist_classifier")