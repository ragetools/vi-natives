---
ns: PED
confidence: rage.tools estimate low
---
## _GET_STAT_CAP_FOR_PED

```c
// 0xF377EDDFD1720842
float _GET_STAT_CAP_FOR_PED(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCEA30",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_STAT_CAP_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, slot<6) -> ped component +0x58 character id, binary search in table DAT_1478aba10 (0x948-byte records, enabled byte), float at slot*0x18; -1.0 default; scripts compare it as a maximum against 0x5F561C8939A0B416's value"
}
```
