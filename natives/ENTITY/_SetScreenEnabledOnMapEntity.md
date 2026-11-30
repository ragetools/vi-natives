---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SCREEN_ENABLED_ON_MAP_ENTITY

```c
// 0xBF35B4D438C3A2A1
void _SET_SCREEN_ENABLED_ON_MAP_ENTITY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16CD0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SCREEN_ENABLED_ON_MAP_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23250: resolves a map entity handle, then the same per-entity record flag +0x14 (143c23280/14260cc00) as 0x86F7; stuntpromoterlaunchparty clears it after 0xE309(mapEntity,0,channel) while switching a screen"
}
```
