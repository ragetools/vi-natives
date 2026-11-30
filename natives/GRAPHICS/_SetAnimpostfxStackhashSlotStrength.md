---
ns: GRAPHICS
aliases: ["_SET_ANIMPOSTFX_STACK_WEIGHT"]
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_STACKHASH_SLOT_STRENGTH

```c
// 0x547E6D1C1BBD6D88
void _SET_ANIMPOSTFX_STACKHASH_SLOT_STRENGTH(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C126B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_STACKHASH_SLOT_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, index, float) acts only when 0<=value<=1, looks up the postfx by hash (FUN_140494d20) and checks index < its layer count (+4 of 0x70 record); smugglerdeliverymission lerps the value every frame with index 0."
}
```
