---
ns: SCRIPT
aliases: ["SET_GAME_MODE_PARAM"]
confidence: rage.tools estimate low
---
## _REGISTER_GLOBAL_SAVE_DATA

```c
// 0x23C6CA4EAF1F38F6
void _REGISTER_GLOBAL_SAVE_DATA(Any p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x0450B160",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_GLOBAL_SAVE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate, delegate, typeof) -> 1417b67b0(d1, d2, category 0x10, type, 1): the save-data registry of 0x1044/0x4EA8 with the fixed 0x10 (global) category that 0x2770 clears; gamemodes Method_5 passes two delegates and a type"
}
```
