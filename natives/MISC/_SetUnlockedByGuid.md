---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_UNLOCKED_BY_GUID

```c
// 0x7467DC6EF5A16C74
void _SET_UNLOCKED_BY_GUID(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A918B0",
 "calls": 92,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_UNLOCKED_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "(System.Guid 2 cells, bool): folds the GUID to a key (145258940) and sets the bool on the GUID-keyed map 14a922c08 (141d1ea70); getter 0x4EF42D5028285F5F; 93 calls with constant GUIDs, toggled at mission steps"
}
```
