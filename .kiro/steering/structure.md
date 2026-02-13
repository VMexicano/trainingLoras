# Project Structure

## Root Directory

- `webui.py` - Main application entry point (Gradio UI and API server)
- `launch.py` - Launcher that handles environment setup and starts webui.py
- `webui-user.bat` / `webui.sh` - User-configurable launch scripts
- `config.json` - Runtime configuration
- `requirements.txt` - Python dependencies

## Core Directories

### `/modules`
Core application logic organized by functionality:

- **UI Components**: `ui.py`, `ui_*.py` - Gradio interface definitions
- **Image Generation**: `txt2img.py`, `img2img.py`, `processing.py`
- **Model Management**: `sd_models.py`, `sd_models_*.py`, `modelloader.py`
- **Sampling**: `sd_samplers*.py`, `sd_schedulers.py`
- **Extensions**: `extensions.py`, `extra_networks*.py`
- **Utilities**: `images.py`, `devices.py`, `paths.py`, `shared.py`
- **Initialization**: `initialize.py`, `initialize_util.py`, `launch_utils.py`

**Subdirectories:**
- `/modules/api` - REST API implementation
- `/modules/models` - Model architecture definitions
- `/modules/processing_scripts` - Image processing scripts
- `/modules/textual_inversion` - Textual inversion training
- `/modules/hypernetworks` - Hypernetwork training

### `/scripts`
Custom processing scripts that extend functionality:
- `xyz_grid.py` - Parameter grid generation
- `prompt_matrix.py` - Prompt combination testing
- `sd_upscale.py` - Stable Diffusion upscaling
- `img2imgalt.py` - Alternative img2img implementation
- `postprocessing_*.py` - Post-processing operations

### `/extensions-builtin`
Built-in extensions (each in own subdirectory):
- `Lora` - LoRA model support
- `LDSR`, `ScuNET`, `SwinIR` - Upscaling models
- `canvas-zoom-and-pan` - UI enhancement
- `hypertile` - Performance optimization
- `postprocessing-for-training` - Training utilities

### `/extensions`
User-installed extensions (empty by default)

### `/configs`
Model configuration YAML files:
- `v1-inference.yaml` - SD 1.x config
- `sd_xl_inpaint.yaml` - SDXL inpainting
- `sd3-inference.yaml` - SD3 config

### `/models`
Model storage (created at runtime):
- `/models/Stable-diffusion` - Checkpoint files
- `/models/VAE` - VAE models
- `/models/Lora` - LoRA models
- `/models/hypernetworks` - Hypernetwork models
- `/models/ESRGAN`, `/models/RealESRGAN`, etc. - Upscaler models

### `/embeddings`
Textual inversion embeddings

### `/html`
HTML templates for UI components:
- `extra-networks-*.html` - Extra networks UI templates
- `licenses.html` - License information

### `/javascript`
Frontend JavaScript files served by Gradio

### `/localizations`
Translation files for UI localization

### `/repositories`
Git submodules for external dependencies (created at runtime)

### `/cache`
Runtime cache for model metadata and hashes

## Configuration Files

- `.eslintrc.js` - JavaScript linting rules
- `.pylintrc` - Python linting configuration (disabled)
- `pyproject.toml` - Ruff formatter and pytest configuration
- `.gitignore` - Git ignore patterns
- `CHANGELOG.md` - Version history
- `CITATION.cff` - Citation information

## Architecture Patterns

### Module Organization
- Functionality grouped by feature (UI, models, processing, etc.)
- Shared state in `modules/shared.py`
- Command-line options in `modules/cmd_args.py` and `modules/shared_cmd_options.py`
- Script callbacks for extension hooks in `modules/script_callbacks.py`

### Extension System
- Extensions in `/extensions` or `/extensions-builtin`
- Each extension can have: `scripts/`, `javascript/`, `style.css`, `preload.py`
- Extensions register via script callbacks
- UI extensions add tabs or modify existing UI

### Script System
- Scripts in `/scripts` directory extend processing
- Inherit from base classes in `modules/scripts.py`
- Automatically discovered and loaded at runtime
- Can add UI elements and modify processing pipeline

### Model Loading
- Models loaded on-demand from `/models` subdirectories
- Safetensors format preferred for security
- Checkpoint merging and VAE swapping supported
- Model hashing for identification and caching
