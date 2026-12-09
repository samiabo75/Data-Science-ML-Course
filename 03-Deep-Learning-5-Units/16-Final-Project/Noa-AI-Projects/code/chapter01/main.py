from pathlib import Path
import numpy as np
import keras

# Resolve files relative to this script, not the working directory.
folder = Path(__file__).resolve().parent / 'models'
model = keras.models.load_model(folder / 'iris.keras', compile=False)
with np.load(folder / 'iris_scaler.npz') as scaler:
    mean = scaler['mean']
    scale = scaler['scale']


def predict(raw):
    # Same feature order and standardization as Chapter 19.
    x = ((raw - mean) / scale).astype('float32')
    return model.predict(x, verbose=0).ravel()


# Compare to the saved reference outputs, before accepting user input.
with np.load(folder / 'iris_reference.npz') as reference:
    expected = reference['p']
    actual = predict(reference['raw'])

print('Maximum difference:', np.max(np.abs(actual - expected)))
if not np.allclose(actual, expected, atol=1e-6, rtol=1e-5):
    raise ValueError('Prediction comparison failed')
if not np.array_equal(actual >= 0.5, expected >= 0.5):
    raise ValueError('Class comparison failed')
print('Prediction comparison passed')

pl = float(input('Petal length (cm): '))
pw = float(input('Petal width (cm): '))
if not np.isfinite(pl) or not np.isfinite(pw) or pl <= 0 or pw <= 0:
    print('Enter positive, finite measurements.')
else:
    raw = np.array([[pl, pw]])
    p = float(predict(raw)[0])
    print(f'Model score for Versicolor: {p:.4f}')
    if p >= 0.5:
        print('Prediction: Versicolor')
    else:
        print('Prediction: Not Versicolor')
