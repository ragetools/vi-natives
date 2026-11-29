---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_ON_DOOR_FLAG_CHANGED

```c
// 0x399E0B206844DDFF
void _REGISTER_ON_DOOR_FLAG_CHANGED(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD5A00",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(door id, delegate) -> void: 143cdf880 -> 142c16bc0 resolves the door (14135ee10), bumps its listener count +0x26 and adds the delegate; the shipped _UNREGISTER_DOOR_FLAG_CHANGED_HANDLER removes from that list; scripts pass new System.Delegate(...); REGISTER_ON sorts between _REGISTER_HATED_TARGETS_IN_AREA and _REGISTER_PEDS_IN_AREA_AS_TARGETS, before 0x313A (open-ratio listener)"
}
```
