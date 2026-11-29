---
ns: PED
aliases: ["_SET_PED_INCAPACITATION_FLAGS"]
confidence: rage.tools estimate low
---
## _SET_PED_DOWNED_FLAG

```c
// 0x307E45B8298490C4
void _SET_PED_DOWNED_FLAG(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD8B40",
 "calls": 87,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DOWNED_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,flagmask,bool): component 0x15 config (+0x20)->+0x218 set/clear bits, defaults built from ped info bytes +0x80.. (FUN_14151a7e0); flags 0x2000/0x8000/0x20000/0x40000 used with SET_PED_CAN_BE_INCAPACITATED; the shipped estimate _SET_PED_INCAPACITATION_FLAGS breaks order, the name must sit in (SET_PED_DIES_WHEN_INJURED, _SET_PED_DRUNKNESS)"
}
```
