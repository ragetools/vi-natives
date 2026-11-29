---
ns: MISC
confidence: rage.tools estimate low
---
## _FETCH_COMPOUND_SLOT_DATA

```c
// 0x5C9CF2457D368D8B
BOOL _FETCH_COMPOUND_SLOT_DATA(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C08780",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_FETCH_COMPOUND_SLOT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, slot 0/1, &struct) -> bool: thunk 142afab00 copies {u64, byte, byte} out of record +0x38/+0x48 (142afaad0), the read twin of 80FB; bracket _EVENT_SET_PED_BLOCKED_RESPONSES.._FIND_ENTITY_LOOTING_PED forces E/F"
}
```
