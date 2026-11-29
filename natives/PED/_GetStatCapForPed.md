---
ns: PED
confidence: rage.tools estimate low
---
## _GET_STAT_CAP_FOR_PED

```c
// 0xF377EDDFD1720842
float _GET_STAT_CAP_FOR_PED(Entity p0, int p1);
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
 "estimate_evidence": "confidence:low: (ped, index) -> FUN_142b84a30: ped component 0x12 +0x58 character id into the persistent-character table DAT_1478aba10 (0x948-byte records), slot index <= 5 at +0x850 stride 0x18, float [0]; default -1; scripts require it > 0 and >= 0x5F561C8939A0B416(ped, 1) (the current value); noun is a guess"
}
```
