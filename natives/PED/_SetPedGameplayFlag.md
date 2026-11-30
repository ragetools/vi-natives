---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_GAMEPLAY_FLAG

```c
// 0x1EA21DD31BB8EA95
void _SET_PED_GAMEPLAY_FLAG(Ped p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD8E60",
 "calls": 153,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_GAMEPLAY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,flag,bool,bool): FUN_1421446d0 sets/clears bit flag of the bitset at +0x2f0 (second bool picks the word +4) in ped component 0x20 (FUN_144eda820); scripts toggle flag 3 on the player beside SET_PED_CONFIG_FLAG 66."
}
```
