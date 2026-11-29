---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_SCRIPT_STATE

```c
// 0x54F7DAE69D416CF8
int _GET_PED_SCRIPT_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC1E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_SCRIPT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> int: 1444d17b0 ped component 0x46 (144da10f0) +0x120 keyed value 0x3c (144e92640), sign-extended byte, -1 if absent; one site compares the player's value with 3; unordered region, name guessed"
}
```
