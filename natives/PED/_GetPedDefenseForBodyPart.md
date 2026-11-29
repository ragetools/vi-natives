---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_DEFENSE_FOR_BODY_PART

```c
// 0x5F561C8939A0B416
float _GET_PED_DEFENSE_FOR_BODY_PART(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC3B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_DEFENSE_FOR_BODY_PART",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, part) -> float: FUN_142b84c70, the armour module beside 0x8A0D's FUN_142b84b60 (item lookup in DAT_147bdcfe8), default -1; script reads it and 0xF377EDDFD1720842 with part 1 and divides; meaning unknown"
}
```
