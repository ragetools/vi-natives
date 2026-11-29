---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_DOOR_ENTITY_FLAG

```c
// 0xCC07BD2C9EB2F4BA
void _RESET_DOOR_ENTITY_FLAG(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD6120",
 "calls": 98,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_DOOR_ENTITY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door id (FUN_1417ca600) -> entity +0x2C -> door component FUN_144fbbe70 -> FUN_141219830 clears byte +0x90; scripts call it right after _REQUEST_DOOR_FLAGS; meaning of +0x90 not read; RESET_DOOR_* fits between _REQUEST_DOOR_FLAGS and _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH"
}
```
