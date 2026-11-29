---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_STORED_PERSCHAR_OUTFIT

```c
// 0xA70D7ED4A603BE28
BOOL _RESET_STORED_PERSCHAR_OUTFIT(int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8FB10",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_RESET_STORED_PERSCHAR_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, outfit hash, &out) -> bool: FUN_143e97280 writes FUN_1427c3000's value to out, then FUN_1427c51f0 finds the collection handle stored for (perschar, outfit) (FUN_1427c30e0), removes it from the perschar record (FUN_1427c4bb0 on DAT_1478aba10, 0x948 records, outfit key check FUN_142778150) and frees the slot (FUN_141ad8a70, the pool _RELEASE_OUTFIT_COLLECTION frees); "
}
```
