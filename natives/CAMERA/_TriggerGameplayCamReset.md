---
ns: CAMERA
confidence: rage.tools estimate low
---
## _TRIGGER_GAMEPLAY_CAM_RESET

```c
// 0x9EFCFC119E5203FE
void _TRIGGER_GAMEPLAY_CAM_RESET();
```

## Research
```json
{
 "rva": "0x03CD9770",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "CAMERA::_TRIGGER_GAMEPLAY_CAM_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "(): 0x143cdbc20 clears bytes +0xb85/+0xb8b of the gameplay director 0x1499fece8 and, if +0xb8b was set and +0xb70 ~0, ors 0x4c into flags +0xc4 of its +0x238 object; called after unfreezing the player."
}
```
