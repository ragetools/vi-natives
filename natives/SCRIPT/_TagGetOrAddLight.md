---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_LIGHT

```c
// 0x00C44276B5567FED
BOOL _TAG_GET_OR_ADD_LIGHT(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466DC0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> bool: 145c64e10 -> 141eb4650, the find-or-add worker on the scope list that 142a047a0 reads (+0x208/+0x210); type word unidentified, only the family order ITEM < x < 0x3810 < 0xE0A3 < ped places it; called with scope 'main'"
}
```
