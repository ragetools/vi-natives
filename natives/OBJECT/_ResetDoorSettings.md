---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_DOOR_SETTINGS

```c
// 0xA2A64F95E82383DD
void _RESET_DOOR_SETTINGS(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD6170",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_DOOR_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "Door component: takes the default entry (door data +0x50 or global default) from table 0x147c22948, stores its index at +0x106 and refreshes the entity when it changed; paired with 0x3B63 in cleanup."
}
```
