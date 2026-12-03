from pathlib import Path
import platform
import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.preprocessing import StandardScaler

base = Path(__file__).resolve().parent
df = pd.read_csv(base / 'datos_vigas_test08.csv')
cols = ['L_m', 'b_m', 'h_m', 'E_Pa', 'P_N']
X = df[cols].to_numpy()
y = df['delta_mm'].to_numpy()
groups = df['beam_id']
assert len(df) == 60 and groups.nunique() == 12
assert groups.value_counts().eq(5).all()
assert not df.duplicated(['beam_id', 'case_id']).any()
assert np.isfinite(X).all() and (X > 0).all() and np.isfinite(y).all()
# Diagnóstico reproducible de la partición original, sin entrenar modelos.
a, b = train_test_split(np.arange(len(df)), test_size=.2, random_state=7)
print('Solapamiento original:', sorted(set(groups.iloc[a]) & set(groups.iloc[b])))
# Primero separar estructuras completas; 20% de grupos, redondeado hacia arriba.
train, test = next(GroupShuffleSplit(n_splits=1, test_size=.2, random_state=7).split(X, y, groups))
g_train, g_test = set(groups.iloc[train]), set(groups.iloc[test])
assert g_train.isdisjoint(g_test)
assert len(train) + len(test) == len(df) and g_train | g_test == set(groups)
scaler = StandardScaler()
X_train = scaler.fit_transform(X[train])
X_test = scaler.transform(X[test])
y_train, y_test = y[train], y[test]
np.testing.assert_allclose(scaler.mean_, X[train].mean(axis=0))
np.testing.assert_allclose(scaler.var_, X[train].var(axis=0))
assert scaler.n_samples_seen_ == len(train)
np.testing.assert_allclose(X_train.mean(axis=0), 0, atol=1e-10)
# Baseline independiente de las etiquetas: magnitud de flecha en mm.
L, width, h, E, P = X[test].T
I = width * h**3 / 12
pred = 1000 * P * L**3 / (3 * E * I)
err = np.abs(pred - y_test)
result = df.iloc[test][['beam_id', 'case_id', 'delta_mm']].copy()
result['baseline_mm'] = pred
result['error_abs_mm'] = err
result.to_csv(base / 'baseline_test.csv', index=False)
partition = df[['beam_id', 'case_id']].copy()
partition['particion'] = 'train'
partition.loc[test, 'particion'] = 'test'
partition.to_csv(base / 'particiones.csv', index=False)
print('Train:', X_train.shape, sorted(g_train))
print('Test:', X_test.shape, sorted(g_test))
print('Intersección:', sorted(g_train & g_test))
print('Controles de grupos y escalador: OK')
print('MAE baseline (mm): %.6f' % err.mean())
print('Error máximo (mm): %.6f' % err.max())
print('MAE por viga (mm):\n' + result.groupby('beam_id')['error_abs_mm'].mean().to_string())
print('Versiones:', platform.python_version(), np.__version__, pd.__version__, sklearn.__version__)
