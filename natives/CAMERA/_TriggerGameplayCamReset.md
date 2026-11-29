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
 "estimate_evidence": "confidence:low: (): 0x143cdbc20 calls 0x14420f340 on the gameplay director 0x145073c10; scripts call it after setting the move-blend state (0xD1E1C64DF6DEA04F) and before _SPECIAL_ABILITY_SET_DISABLED; effect not traced; TRIGGER_ follows 0x2C3F's estimate in this TR.. stretch"
}
```
