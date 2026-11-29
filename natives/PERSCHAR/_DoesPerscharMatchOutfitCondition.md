---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _DOES_PERSCHAR_MATCH_OUTFIT_CONDITION

```c
// 0x99AD1AF85893C271
BOOL _DOES_PERSCHAR_MATCH_OUTFIT_CONDITION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83E10",
 "calls": 58,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_DOES_PERSCHAR_MATCH_OUTFIT_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: charHash + hash -> 1427a3dc0: perschar 145168730 -> ped (+0x38 -> +0x1b0 handle), entry in DAT_14ab569e0, 1427a3bc0 checks the ped's appearance against it using the kit table, entry byte +0x1d adds a check of the 0x948 perschar record; perschar twin of 0x96E9"
}
```
