---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRY_GET_SPAWN_POINT_FOR_GUID

```c
// 0xBDC5878F83A3A124
BOOL _TRY_GET_SPAWN_POINT_FOR_GUID(Entity p0, int p1, Any* p2, Any* p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A96960",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "SCRIPT::_TRY_GET_SPAWN_POINT_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, kind, &int, &vec3, &float) -> bool: 144a99170 finds the content entry (DAT_14a922c08), 141fc5960(entry, kind) finds a child component and returns its id (+0x10) or position +0x10 / +0x40 with heading +0x20 / +0x50; callers pass kind 2 then 0 and teleport or check IS_PLAYER_SWITCH_IN_PROGRESS; followed by _IS_OBJECT_GUID_IN_STATE(guid, 2)"
}
```
