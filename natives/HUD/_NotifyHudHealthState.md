---
ns: HUD
confidence: rage.tools estimate low
---
## _NOTIFY_HUD_HEALTH_STATE

```c
// 0xAD4B41008393E020
void _NOTIFY_HUD_HEALTH_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C12C0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_NOTIFY_HUD_HEALTH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: thunk FUN_1458485c0(int) -> FUN_1458fb060(value, 2, 0, 0) fires the UI signal list DAT_149e24ba0; shared passes 0 next to GET_ENTITY_HEALTH/GET_PED_MAX_HEALTH and 3 after a health change; the health word is guessed"
}
```
