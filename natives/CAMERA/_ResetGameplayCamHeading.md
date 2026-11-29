---
ns: CAMERA
confidence: rage.tools exe-behaviour
---
## _RESET_GAMEPLAY_CAM_HEADING

```c
// 0x4AFC387AA4203167
void _RESET_GAMEPLAY_CAM_HEADING();
```

## Research
```json
{
 "rva": "0x03CD6250",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 14422d0d0(0) reads heading/pitch (141b43f90) and resets only the heading (141b43e50, wraps by 2pi) of the gameplay cam 0x149a62808; the heading half of _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH, which it sorts after"
}
```
