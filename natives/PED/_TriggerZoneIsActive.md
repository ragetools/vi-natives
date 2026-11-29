---
ns: PED
aliases: ["_CREATE_GUARD_ZONE_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _TRIGGER_ZONE_IS_ACTIVE

```c
// 0x9DB8A12CF2B48817
BOOL _TRIGGER_ZONE_IS_ACTIVE(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDC6F0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_TRIGGER_ZONE_IS_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, ...) -> bool: FUN_144bddcd0 looks the id up in the hash map DAT_14a9e9058 (+0x78 buckets, +0x80 count) and returns FUN_1419fbab0/FUN_1418ff2b0 on the entry object; no call site found by hash; subsystem unknown; bracket _TOGGLE_PLAYER_PED_FLINCH < x < _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP"
}
```
