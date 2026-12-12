# DemoPackage

NovaVision için iki executor'lı demo görüntü işleme paketi.

## Executor'lar

### 1. Filter (1 giriş, 1 çıkış)
- **Giriş:** `inputImage`, tek görüntü
- **Çıkış:** `outputImage`, filtrelenmiş görüntü
- **Filter Type** (dependentDropdown):
  - **Blur:** `Kernel Size` (textInput, sayı) + `Blur Type` (dropdownlist: Gaussian / Median)
  - **Threshold:** `Threshold Value` (textInput, sayı, 0-255) + `Invert` (dropdownlist: Enable / Disable)

### 2. Blend (2 giriş, 2 çıkış)
- **Girişler:** `inputImageOne`, `inputImageTwo`
- **Çıkışlar:** `outputBlendedImage` (birleşik görüntü), `outputDifferenceImage` (iki görüntünün farkı)
- **Blend Mode** (dependentDropdown):
  - **Weighted:** `Alpha` (textInput, sayı, 0.0-1.0) + `Grayscale` (dropdownlist: Enable / Disable)
  - **Maximum:** `Brightness` (textInput, sayı, -100 ile 100 arası) + `Normalize Difference` (dropdownlist: Enable / Disable)

İki görüntü farklı boyuttaysa, ikinci görüntü birincinin boyutuna getirilir.

## Dosya yapısı
```
src/
├── executors/
│   ├── Filter.py
│   └── Blend.py
├── models/
│   └── PackageModel.py
└── utils/
    └── response.py
```
