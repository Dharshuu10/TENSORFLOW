from data_loader import load_noisy_mnist
from autoencoder import build_autoencoder

(x_train_noisy, x_train_clean, _), (x_test_noisy, x_test_clean, _) = load_noisy_mnist()

autoencoder = build_autoencoder()
autoencoder.summary()

autoencoder.fit(
    x_train_noisy, x_train_clean,
    epochs=10,
    batch_size=128,
    validation_data=(x_test_noisy, x_test_clean)
)

autoencoder.save("mnist_autoencoder")