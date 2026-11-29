---
ns: MISC
confidence: rage.tools estimate low
---
## _ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE

```c
// 0xB55A9FF9567B7181
BOOL _ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C05920",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> bool: 142afc120: activity count (+0xb8) != 0 and every activity's count (142afa460 +0) >= its max (142afbee0/142afa010); bracket APPLY_FORCE_TO_ENTITY..ATTACH_ENTITY_TO_ENTITY_PHYSICALLY"
}
```
