---
ns: PED
aliases: ["_START_PED_ATTACHED_EFFECTS"]
confidence: rage.tools exe-ghidra-consensus
---
## _START_PED_WETNESS_EFFECT

```c
// 0x44AA727631184CF8
void _START_PED_WETNESS_EFFECT(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDC310",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_144bde840: ped component 0x49 (shared with CLEAR_PED_WETNESS) walks the shader entry list and writes the float at +0x138 to each. Called beside SET_PED_WETNESS_HEIGHT/_SET_PED_WETNESS_AMOUNT 1.0 in crop dusting and a stunt plane. | blind second reading: _START_PED_WEAPON_WETNESS"
}
```
