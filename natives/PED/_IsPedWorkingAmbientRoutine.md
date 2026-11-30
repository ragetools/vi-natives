---
ns: PED
aliases: ["_IS_PED_WEAPON_ARMED"]
confidence: rage.tools estimate low
---
## _IS_PED_WORKING_AMBIENT_ROUTINE

```c
// 0x9F0E5AAAC37EC2B4
BOOL _IS_PED_WORKING_AMBIENT_ROUTINE(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044C0AF0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_WORKING_AMBIENT_ROUTINE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3ef0: ped component FUN_14520f7a0 +0x10 bit 0; first bool also requires bit 15, second requires +0x370 bit 2 clear; scripts act when false and IS_PED_STILL"
}
```
