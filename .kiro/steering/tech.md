# Technology Stack

## Core Technologies

- **Language**: Python 3.10+ (3.10.6 recommended, newer versions may have torch compatibility issues)
- **Web Framework**: Gradio 3.41.2 (UI framework)
- **API Framework**: FastAPI 0.90.1+
- **ML Framework**: PyTorch with torchvision, torchdiffeq, torchsde
- **Transformers**: Hugging Face transformers 4.30.2

## Key Dependencies

- **Image Processing**: Pillow, scikit-image, kornia, resize-right
- **ML Models**: accelerate, pytorch_lightning, safetensors
- **Face Restoration**: facexlib, clean-fid
- **Utilities**: GitPython, omegaconf, einops, inflection, jsonmerge
- **Optimization**: xformers (optional, for performance on select GPUs)

## JavaScript/Frontend

- **Linting**: ESLint with custom configuration
- **Style**: 4-space indentation, semicolons required, Unix line endings
- **Build**: No build step required (vanilla JS served by Gradio)

## Python Code Style

- **Linting**: Pylint (all checks currently disabled in .pylintrc)
- **Formatting**: Ruff configured in pyproject.toml
  - Target: Python 3.9+
  - Enabled: flake8-bugbear (B), complexity (C), isort (I), warnings (W)
  - Line length: Not enforced (E501 ignored)
- **Type Checking**: Not enforced

## Common Commands

### Running the Application

**Windows:**
```cmd
webui-user.bat
```

**Linux/macOS:**
```bash
./webui.sh
```

### Development

**Lint JavaScript:**
```cmd
npm run lint
npm run fix
```

**Python Linting:**
```bash
ruff check .
```

### Launch Options

Configure in `webui-user.bat` (Windows) or `webui-user.sh` (Linux/macOS):
- `--xformers`: Enable xformers optimization
- `--opt-sdp-attention`: Use scaled dot product attention
- `--no-half`: Disable half precision (for compatibility)
- `--api`: Enable API server
- `--port`: Specify port (default 7860)
- `--share`: Create public Gradio share link
- `--nowebui`: Run API-only mode

### Environment Setup

The launch scripts handle:
- Virtual environment creation (venv)
- Dependency installation
- GPU detection and configuration (NVIDIA, AMD, Intel)
- TCMalloc setup for memory optimization (Linux)

## GPU Support

- **NVIDIA**: Primary support with CUDA
- **AMD**: ROCm support (specific versions for different GPU generations)
- **Intel**: CPU and GPU support via OpenVINO
- **Ascend NPUs**: External support available
