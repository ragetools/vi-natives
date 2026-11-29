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
 "estimate_evidence": "confidence:low: (System.Guid, bool) -> 145258940 folds the 16-byte GUID to a key, 141d1ea70(key,bool,0) on the GUID-keyed map 14a922c08 (stride 0x110, record +0x18); getter 0x4EF42D5028285F5F; callers pass literal or stored GUIDs beside volume checks; not an entity (scripthook-vi's flow:Entity is wrong); meaning unknown"
}
```
