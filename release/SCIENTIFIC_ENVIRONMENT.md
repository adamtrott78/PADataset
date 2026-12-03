# Scientific environment boundaries

The release separates **paper-asset reproduction** from **full scientific execution**.

## Paper figures/tables

Validated clean-clone smoke:

- Python 3.11
- NumPy
- Pandas
- Matplotlib

Install with:

```bash
python -m pip install -r reproducibility/requirements-render.txt
```

This is the only environment required to regenerate the frozen figure/table assets from tracked CSV/JSON evidence.

## DQNGuard / PyTorch scientific pipeline

The included scientific source uses the PADataset feature/cache and model stack. The repository lineage includes:

- NumPy/SciPy;
- PyTorch;
- h5py for HDF5-backed caches;
- the model/evaluation modules included in the curated package.

A complete training/evaluation run additionally requires the correct frozen feature-cache payload and saved run/checkpoint artifacts. Those large artifacts are not tracked in Git and are not reconstructed by the public-release task.

## DQN-IDS-style comparator

The RF-adapted comparator uses TensorFlow/Keras and a separate backbone implementation. It is not interchangeable with the PyTorch backbone.

## Raw RF acquisition/preprocessing

RF generation/capture/banking uses MATLAB plus protocol-specific toolboxes and compatible SDR hardware. The public dataset package is intended to make released data usable without owning the original radios.

## Reproducibility boundary

The current clean-clone CI validates deterministic reduction of frozen result evidence into paper assets. It does **not** claim that fresh model training or SDR capture has been reproduced in GitHub Actions.

The final data release must bind the exact payload/cache bytes with SHA-256 manifests before full scientific reruns can be claimed.
