---
ns: PED
aliases: ["_SET_PED_STAMINA_INFINITE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_STAMINA_ENABLED

```c
// 0x220270C5B0DFC3A8
void _SET_PED_STAMINA_ENABLED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BDA730",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Component 0x33 (FUN_144da6540) +0x1009 bit 4 = !toggle. Scripts set 1 while restoring _CLEAR_PED_MAX_MOVE_BLEND_RATIO and _SET_STAMINA_RECHARGE_MULTIPLIER(1.0). | third blind reading agrees: _SET_PED_STAMINA_ENABLED"
}
```
