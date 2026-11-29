---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_PED_MATCH_OUTFIT_CONDITION

```c
// 0x96E960A6566F49B5
BOOL _DOES_PED_MATCH_OUTFIT_CONDITION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83DB0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_DOES_PED_MATCH_OUTFIT_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped + hash -> 140fa2820: hash looked up in sorted 0x30-byte table DAT_14ab569e0 (outfit manager 145c7c9d0); a perschar ped (component +0x58 valid in DAT_14aae3b70) forwards to 0x99AD's core 1427a3dc0, otherwise 1402255d0 on appearance component 7; literals 0xF263EEE5, 0x434FA23F shared with 0x99AD; what the condition hashes mean is unknown"
}
```
