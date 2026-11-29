---
ns: LAW
confidence: rage.tools estimate medium
---
## _IS_GUARD_PED_INVESTIGATING

```c
// 0xC0B8505228BC3BD6
BOOL _IS_GUARD_PED_INVESTIGATING(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD2150",
 "calls": 160,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_GUARD_PED_INVESTIGATING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among IS_PED_VISIBILITY_TRACKED < IS_PED_USING_ACTION_MODE_2 < IS_PERSISTENT_CHARACTER_DEAD < IS_PERSISTENT_CHARACTER_VALID < IS_GUARD_PED_INVESTIGATING < IS_USING_KEYBOARD_AND_MOUSE < IS_USING_SLIPSTREAM < KNOCK_OFF_PED_PROP < NAVMESH_CLEAR_REQUESTED_PATH; "
}
```
