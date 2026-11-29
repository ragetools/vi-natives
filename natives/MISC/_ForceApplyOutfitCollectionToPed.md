---
ns: MISC
confidence: rage.tools estimate low
---
## _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED

```c
// 0x445E49C55E96BD9E
BOOL _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED(int p0, Any p1, Entity p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E84630",
 "calls": 13,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_FORCE_APPLY_OUTFIT_COLLECTION_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (collection, i64 split into two hashes, ped, flags e.g. 128) -> bool via 142772770(coll, ped, &pair, 0, 0, flags): large routine (0x2000-byte stack) walking the outfit and kit tables (143e479a0, 140065fb0) and DAT_14ab568ec/f0 to dress the ped; scripts pass _GET_HANDLE_OF_PERSCHAR_OUTFIT and PLAYER_PED_ID; FORCE only fills the F bracket (FIRE_SINGLE_BULLET..FORCE_LIGHTNING_FLASH)"
}
```
