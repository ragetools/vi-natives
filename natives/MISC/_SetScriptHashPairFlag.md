---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_HASH_PAIR_FLAG

```c
// 0xEEDDB7D504899937
void _SET_SCRIPT_HASH_PAIR_FLAG(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A911C0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_HASH_PAIR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hashA, int, bool) -> 64-bit key (a<<32 | b) added to (141f903c0) or removed from (14260c2f0) hash set 14a922eb8; e.g. (0xEF7BAC9E, id, 1/0) with a counter mirrored into 0xB4856771BA4C94BC(3, count>0); meaning unknown"
}
```
