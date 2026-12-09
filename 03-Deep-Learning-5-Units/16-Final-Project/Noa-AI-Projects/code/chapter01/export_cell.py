# Run after Chapter 19's Iris model is trained; iris and scaler must be that pair.
from pathlib import Path
import numpy as np

folder = Path('models')
folder.mkdir(exist_ok=True)
raw = np.array([[1.4, 0.2], [4.5, 1.5], [6.0, 2.0]])
x = scaler.transform(raw).astype('float32')
p = iris.predict(x, verbose=0).ravel()
iris.save(folder / 'iris.keras')
np.savez(folder / 'iris_scaler.npz', mean=scaler.mean_, scale=scaler.scale_)
np.savez(folder / 'iris_reference.npz', raw=raw, p=p)
print(p)
