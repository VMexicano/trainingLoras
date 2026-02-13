# Stable Diffusion WebUI - Copilot Instructions

## Architecture Overview
Esta aplicación es una interfaz web para Stable Diffusion construida con **Gradio** y PyTorch. Los componentes principales:

- **Entry Points**: [`launch.py`](launch.py) (inicialización y setup) → [`webui.py`](webui.py) (servidor web)
- **UI Layer**: [`modules/ui.py`](modules/ui.py) (interfaz Gradio) + [`javascript/`](javascript/) (frontend interactivo)
- **Processing Core**: [`modules/processing.py`](modules/processing.py) (txt2img/img2img), [`modules/sd_models.py`](modules/sd_models.py) (model loading)
- **Extensions**: [`extensions-builtin/`](extensions-builtin/) (core) + [`extensions/`](extensions/) (third-party)

## Key Workflows

### Development Setup
- **Windows**: Run [`webui-user.bat`](webui-user.bat) → calls [`webui.bat`](webui.bat) → executes `launch.py`
- **Configuration**: Modify [`webui-user.bat`](webui-user.bat) for custom arguments (e.g., `--xformers`, `--api`)
- **Models**: Place checkpoints in [`models/Stable-diffusion/`](models/Stable-diffusion/)

### Code Organization Patterns
- **Global state**: [`modules/shared.py`](modules/shared.py) contains opts, cmd_opts, device info
- **UI components**: Use [`modules/ui_components.py`](modules/ui_components.py) (FormRow, ToolButton, etc.)
- **Processing pipeline**: Always use [`modules/processing.py`](modules/processing.py) StableDiffusionProcessing classes
- **Model hijacking**: [`modules/sd_hijack.py`](modules/sd_hijack.py) patches model behavior - handle carefully

### Extension Development
- **Structure**: Extension directory must contain `scripts/` folder or be a single Python file
- **Hooks**: Use [`modules/script_callbacks.py`](modules/script_callbacks.py) for lifecycle events
- **Metadata**: Include `metadata.ini` for proper extension recognition
- **Built-ins**: See [`extensions-builtin/`](extensions-builtin/) for reference implementations

## Critical Conventions

### UI Components
```python
# Always use shared UI patterns
from modules.ui_components import FormRow, ToolButton
from modules.shared import opts, cmd_opts
```

### Processing
```python
# Use standard processing classes
from modules.processing import StableDiffusionProcessingTxt2Img
p = StableDiffusionProcessingTxt2Img(prompt="...", width=512, height=512)
```

### Settings
- Settings defined in [`modules/shared_options.py`](modules/shared_options.py) using `OptionInfo`
- UI settings automatically generated from options definitions
- Persist via `opts.save()`, access via `opts.setting_name`

## Testing & Debugging
- **Launch with API**: Add `--api` to [`webui-user.bat`](webui-user.bat) for REST API access
- **Memory debugging**: Use `--medvram` or `--lowvram` flags
- **Extension issues**: Check [`extensions/`](extensions/) vs [`extensions-builtin/`](extensions-builtin/) load order

## Integration Points
- **Gradio callbacks**: UI events in [`modules/ui.py`](modules/ui.py) connect to processing functions
- **Model management**: [`modules/sd_models.py`](modules/sd_models.py) handles checkpoint switching
- **Image generation**: [`modules/processing.py`](modules/processing.py) orchestrates sampling pipeline
- **Extensions lifecycle**: [`modules/extensions.py`](modules/extensions.py) manages loading order and dependencies

## Performance Considerations
- Models loaded on demand via [`modules/sd_models.py`](modules/sd_models.py)
- VRAM optimization through [`modules/lowvram.py`](modules/lowvram.py) and [`modules/devices.py`](modules/devices.py)
- Batch processing handled in [`modules/processing.py`](modules/processing.py) with progress tracking