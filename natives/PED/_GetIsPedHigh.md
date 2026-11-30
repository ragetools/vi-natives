---
ns: PED
aliases: ["IS_PED_HELMET_VISOR_UP"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_PED_HIGH

```c
// 0x9E8C9020C250ADBF
BOOL _GET_IS_PED_HIGH(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB240",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "decision-maker comp FUN_144fdf400 byte +0x10 bit 2; scripts test it on Jason and Lucia next to _IS_PED_DRUNK and _GET_PED_DRUNKNESS; the state is a guess | third blind reading agrees: _GET_IS_PED_HIGH",
 "scripthook_vi_guess": "IS_PED_HELMET_VISOR_UP",
 "scripthook_vi_confidence": "inferred-medium"
}
```
