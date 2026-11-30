---
ns: PED
aliases: ["_SET_PED_WET_HEIGHT_RANGE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_VISUAL_WETNESS_RANGE

```c
// 0x150500A642E44E63
void _SET_PED_VISUAL_WETNESS_RANGE(Ped p0, float min, float max);
```

## Parameters
* **p0**:
* **min**:
* **max**:

## Research
```json
{
 "rva": "0x04BDA9C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Writes two floats to +0x388/+0x38c of the wetness/sweat/dirt component (shared with CLEAR_PED_WETNESS, _CLEAR_PED_SWEAT). One call with -0.24, 0.15 on a combat ped. | third blind reading agrees: _SET_PED_VERTICAL_WETNESS_RANGE"
}
```
