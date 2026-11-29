---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_SCHEDULE

```c
// 0xBF1073DBCB86FCB9
void _ALLOW_PERSCHAR_SCHEDULE(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC67F0",
 "calls": 64,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_SCHEDULE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash \"wyman\"/\"raul\"/\"kenton\"/\"vicki\") -> FUN_144bef6a0: node FUN_144fcd1c0, FUN_14285b9c0(node, 0) clears byte +0x1a2 over the node tree; 0x5B6ECB8753541626 (N..PED_ bracket) sets it to 1; called after _ENABLE_PERSISTENT_CHARACTER and 0x22C4 in cleanups; after 0x22C4, before APPLY_PED_BLOOD_DAMAGE_BY_ZONE; noun guessed"
}
```
