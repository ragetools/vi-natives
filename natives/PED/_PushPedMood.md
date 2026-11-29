---
ns: PED
confidence: rage.tools estimate low
---
## _PUSH_PED_MOOD

```c
// 0x5002B783FE5F3AED
void _PUSH_PED_MOOD(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3A00",
 "calls": 470,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PUSH_PED_MOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> FUN_140d91ee0(ped,hash,0): applies the hash via FUN_140cb4c50 unless present (FUN_1436000d0); literal \"agitated\" among the hashes; next 0x516322E6F37A93FD takes one more arg; sorts before _QUERY_PERSCHAR_INDEX_FROM_HASH; words guessed"
}
```
