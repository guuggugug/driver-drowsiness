# backend/models — model bieu cam tu huan luyen (tuy chon)

Dat 1 file weights va 1 file mo ta cung ten vao day, khoi dong lai backend:

- PyTorch: `expression.pt` / `expression.pth` (luu bang `torch.jit.save(model)` hoac `torch.save(model)`)
- TensorFlow: `expression.h5` / `expression.keras`
- Mo ta `expression.json`:

```json
{"labels": ["alert", "drowsy", "yawn"], "input_size": [64, 64], "grayscale": false,
 "mean": [0.5, 0.5, 0.5], "std": [0.5, 0.5, 0.5], "channels_first": true}
```

Can cai them `torch` hoac `tensorflow` vao `backend/.venv`. Khong co file nao o day thi he thong
chay mac dinh: ExtraTrees (`model_window.joblib`) + luat MediaPipe. Xem `app/core/ml_adapter.py`.
