---
ns: PED
aliases: ["_OVERRIDE_SPECIAL_FOCUS_TYPE_FOR_PED"]
confidence: rage.tools estimate low
---
## _PED_SET_DEAD_EYE_AURA_PRESET

```c
// 0xD552A25ECFC8B5DD
void _PED_SET_DEAD_EYE_AURA_PRESET(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504310",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PED_SET_DEAD_EYE_AURA_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the value to +0x110 of the ped's special ability of class 0x62C2979F (slot +0x70/+0x78); called with 0 or 0x25A7CF01 right after 0xD7A5 sets both focus slots."
}
```
