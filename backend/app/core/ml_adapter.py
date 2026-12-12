"""Adapter cho cac model AI (chuan Plugin/Adapter, KHONG can sua detector.py).

(a) Model trang thai hien co — ExtraTrees (model_window.joblib / model_frame.joblib), nap bang
    chinh detector.load_model(). Khong co file -> che do 'rule' (luat MediaPipe). Detector nhan
    (mode, model) nhu ban desktop.

(b) Model phan loai bieu cam TU HUAN LUYEN — cam vao bang cach dat file trong backend/models/:
      - PyTorch    : <ten>.pt / <ten>.pth  (TorchScript `torch.jit.save` hoac `torch.save(model)`)
      - TensorFlow : <ten>.h5 / <ten>.keras
    kem file mo ta cung ten <ten>.json:
      {"labels": ["alert", "drowsy", "yawn"],   # thu tu dau ra (BAT BUOC)
       "input_size": [64, 64], "grayscale": false,
       "mean": [0.5, 0.5, 0.5], "std": [0.5, 0.5, 0.5],
       "channels_first": true}                  # PyTorch mac dinh true, Keras mac dinh false
    Ket qua bieu cam duoc tra ve client nhu thong tin BO TRO (truong "expression"); quyet dinh
    canh bao van do Detector dam nhiem de giu nguyen cac co che chong bao nham.
    Muon them framework khac: ke thua BaseExpressionClassifier, khai bao trong EXPRESSION_BACKENDS.
"""
from __future__ import annotations

import json
import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np

from . import detector as D

log = logging.getLogger(__name__)

# Nhan model -> trang thai he thong
LABEL_TO_STATE = {
    "alert": "tinh_tao", "awake": "tinh_tao", "normal": "tinh_tao", "neutral": "tinh_tao",
    "drowsy": "buon_ngu", "sleepy": "buon_ngu", "closed": "buon_ngu", "fatigue": "buon_ngu",
    "yawn": "ngap", "yawning": "ngap",
}
MODE_LABELS = {"window": "ExtraTrees (cua so 45 frame) + MediaPipe",
               "frame": "ExtraTrees (tung frame) + MediaPipe",
               "rule": "Chi MediaPipe (luat EAR/MAR/Head Pose)"}


# ─── (a) Model trang thai ────────────────────────────────────────────────────
class ExtraTreesAdapter:
    """Boc detector.load_model: uu tien model_window > model_frame > luat MediaPipe."""

    def __init__(self, window_path: Path, frame_path: Path):
        self.window_path, self.frame_path = window_path, frame_path
        self.mode, self.model = D.load_model(str(window_path), str(frame_path))

    def detector_args(self) -> tuple[str, object]:
        """-> (mode, model) dua thang vao core.detector.Detector."""
        return self.mode, self.model

    def info(self) -> dict:
        path = {"window": self.window_path, "frame": self.frame_path}.get(self.mode)
        return {"mode": self.mode, "label": MODE_LABELS[self.mode],
                "file": path.name if path else None,
                "classes": [int(c) for c in self.model.classes_] if self.model is not None else []}


# ─── (b) Model bieu cam ──────────────────────────────────────────────────────
@dataclass
class ExpressionPrediction:
    label: str
    state: str | None
    confidence: float
    probs: dict[str, float] = field(default_factory=dict)

    def as_dict(self) -> dict:
        return {"label": self.label, "state": self.state, "confidence": round(self.confidence, 4),
                "probs": self.probs}


@dataclass
class ExpressionSpec:
    labels: list[str]
    input_size: tuple[int, int] = (64, 64)
    grayscale: bool = False
    mean: tuple[float, ...] = (0.0, 0.0, 0.0)
    std: tuple[float, ...] = (1.0, 1.0, 1.0)
    channels_first: bool = True

    @classmethod
    def from_json(cls, weights: Path, channels_first_default: bool) -> "ExpressionSpec":
        spec_path = weights.with_suffix(".json")
        if not spec_path.exists():
            raise FileNotFoundError(f"Thieu file mo ta nhan {spec_path.name} cho {weights.name}")
        raw = json.loads(spec_path.read_text(encoding="utf-8"))
        labels = raw.get("labels")
        if not isinstance(labels, list) or not labels:
            raise ValueError(f"{spec_path.name}: 'labels' phai la danh sach khong rong")
        gray = bool(raw.get("grayscale", False))
        n_ch = 1 if gray else 3
        h, w = raw.get("input_size", [64, 64])
        return cls(labels=[str(x) for x in labels], input_size=(int(h), int(w)), grayscale=gray,
                   mean=tuple(raw.get("mean", [0.0] * n_ch)), std=tuple(raw.get("std", [1.0] * n_ch)),
                   channels_first=bool(raw.get("channels_first", channels_first_default)))


class BaseExpressionClassifier(ABC):
    """Interface truu tuong cho model phan loai bieu cam (anh khuon mat BGR -> nhan)."""
    framework = "base"
    channels_first_default = True

    def __init__(self, weights: Path):
        self.weights = weights
        self.spec = ExpressionSpec.from_json(weights, self.channels_first_default)
        self._load()

    @abstractmethod
    def _load(self) -> None:
        """Nap weights vao bo nho."""

    @abstractmethod
    def _forward(self, batch: np.ndarray) -> np.ndarray:
        """batch da tien xu ly -> logits hoac xac suat shape (1, so_nhan)."""

    def preprocess(self, face_bgr: np.ndarray) -> np.ndarray:
        h, w = self.spec.input_size
        img = cv2.resize(face_bgr, (w, h), interpolation=cv2.INTER_AREA)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)[..., None] if self.spec.grayscale \
            else cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        x = (img.astype(np.float32) / 255.0 - np.asarray(self.spec.mean, np.float32)) \
            / np.asarray(self.spec.std, np.float32)
        if self.spec.channels_first:
            x = np.transpose(x, (2, 0, 1))
        return x[None]

    def predict(self, face_bgr: np.ndarray) -> ExpressionPrediction:
        out = np.asarray(self._forward(self.preprocess(face_bgr)), dtype=np.float64).reshape(-1)
        if out.shape[0] != len(self.spec.labels):
            raise ValueError(f"Model tra {out.shape[0]} gia tri nhung file .json khai bao "
                             f"{len(self.spec.labels)} nhan")
        if out.min() < 0 or abs(out.sum() - 1.0) > 1e-3:   # logits -> softmax
            e = np.exp(out - out.max())
            out = e / e.sum()
        i = int(out.argmax())
        label = self.spec.labels[i]
        return ExpressionPrediction(label, LABEL_TO_STATE.get(label.lower()), float(out[i]),
                                    {lab: round(float(p), 4) for lab, p in zip(self.spec.labels, out)})

    def info(self) -> dict:
        return {"framework": self.framework, "file": self.weights.name, "labels": self.spec.labels,
                "input_size": list(self.spec.input_size)}


class TorchExpressionClassifier(BaseExpressionClassifier):
    framework = "pytorch"
    channels_first_default = True

    def _load(self) -> None:
        import torch
        self._torch = torch
        try:
            self.net = torch.jit.load(str(self.weights), map_location="cpu")
        except RuntimeError:
            self.net = torch.load(str(self.weights), map_location="cpu", weights_only=False)
        if not hasattr(self.net, "eval"):
            raise TypeError("File chi chua state_dict: hay luu bang torch.jit.save(model) "
                            "hoac torch.save(model) de nap ma khong can ma nguon kien truc")
        self.net.eval()

    def _forward(self, batch: np.ndarray) -> np.ndarray:
        with self._torch.no_grad():
            return self.net(self._torch.from_numpy(batch)).cpu().numpy()


class KerasExpressionClassifier(BaseExpressionClassifier):
    framework = "tensorflow"
    channels_first_default = False

    def _load(self) -> None:
        import tensorflow as tf
        self.net = tf.keras.models.load_model(str(self.weights), compile=False)

    def _forward(self, batch: np.ndarray) -> np.ndarray:
        return self.net(batch, training=False).numpy()


EXPRESSION_BACKENDS: dict[str, type[BaseExpressionClassifier]] = {
    ".pt": TorchExpressionClassifier, ".pth": TorchExpressionClassifier,
    ".h5": KerasExpressionClassifier, ".keras": KerasExpressionClassifier,
}


@dataclass
class ExpressionLoadResult:
    classifier: BaseExpressionClassifier | None
    status: str          # loaded | disabled | error
    detail: str


def discover_expression_classifier(models_dir: Path) -> ExpressionLoadResult:
    """Tim file weights dau tien trong models_dir. Khong nem loi: tra ve ly do de hien thi."""
    if not models_dir.is_dir():
        return ExpressionLoadResult(None, "disabled", f"Khong co thu muc {models_dir} -> chi dung MediaPipe")
    files = sorted(p for p in models_dir.iterdir() if p.suffix.lower() in EXPRESSION_BACKENDS)
    if not files:
        return ExpressionLoadResult(None, "disabled",
                                    "Chua co file .pt/.pth/.h5/.keras trong backend/models -> chi dung MediaPipe")
    weights = files[0]
    backend = EXPRESSION_BACKENDS[weights.suffix.lower()]
    try:
        clf = backend(weights)
    except ImportError as exc:
        msg = f"Chua cai {'torch' if backend is TorchExpressionClassifier else 'tensorflow'} " \
              f"de nap {weights.name} ({exc})"
        log.warning(msg)
        return ExpressionLoadResult(None, "error", msg)
    except Exception as exc:
        log.exception("Khong nap duoc model bieu cam %s", weights)
        return ExpressionLoadResult(None, "error", f"Loi nap {weights.name}: {type(exc).__name__}: {exc}")
    log.info("Da nap model bieu cam %s (%s)", weights.name, clf.framework)
    return ExpressionLoadResult(clf, "loaded", f"{clf.framework}: {weights.name}")


# ─── Registry dung chung toan server ─────────────────────────────────────────
class MLRegistry:
    def __init__(self, window_path: Path, frame_path: Path, models_dir: Path):
        self.state = ExtraTreesAdapter(window_path, frame_path)
        self.expression = discover_expression_classifier(models_dir)

    def info(self) -> dict:
        e = self.expression
        return {"state_model": self.state.info(),
                "expression_model": {"status": e.status, "detail": e.detail,
                                     **(e.classifier.info() if e.classifier else {})}}
