---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_HAS_ANY_CARRIED_ENTITY

```c
// 0x80307B0A1C8EFD21
BOOL _GET_PED_HAS_ANY_CARRIED_ENTITY(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCC920",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "With p1 set, gets up to 6 carriable entities of the ped (shared with _GET_CARRIABLE_ENTITY_LIST_FROM_PED) and returns true if any has carry state 1, 2 or 5; scripts DETACH_CARRIABLE_ENTITY when true, TASK_CARRIABLE when false.",
 "estimate": "PED::_GET_PED_HAS_ANY_CARRIED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, -) -> bool: with the bool set, FUN_143044f90 gets up to 6 entities of the ped (FUN_14522cfa0) and returns true if any passes FUN_141bd9110; 'carried' is a guess; sorts after GET_PED_GROUP_INDEX"
}
```
