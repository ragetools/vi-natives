---
ns: PED
confidence: rage.tools estimate low
---
## _GET_IS_PED_MATCHING_DEFINITION

```c
// 0xA1619DB3AB5B9C6B
BOOL _GET_IS_PED_MATCHING_DEFINITION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2260",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_IS_PED_MATCHING_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, id) -> bool: CPed, FUN_143b292f0 binary-searches the id in sorted table 0x1492e2808 (0x38-byte entries) and evaluates it against the ped (component flags +0x4d/+0xd9); vehicle twin 0x97C5 with table 0x1492e2848; scripts then call type_4496A7C62D6FA05A.Method_7"
}
```
