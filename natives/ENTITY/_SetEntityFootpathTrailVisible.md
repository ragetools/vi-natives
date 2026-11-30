---
ns: ENTITY
aliases: ["_SET_ENTITY_FOOTPRINTS_ENABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_FOOTPATH_TRAIL_VISIBLE

```c
// 0xA0C567B69BADE54D
void _SET_ENTITY_FOOTPATH_TRAIL_VISIBLE(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C13A00",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes inverted toggle into bit 7 of a flag byte of the tracking-trails component (shared with _REMOVE_ENTITY_FROM_TRACKING_TRAILS); called on peds right after _ADD_ENTITY_TRACKING_TRAILS. | third blind reading agrees: _SET_ENTITY_FOOTPATH_TRAIL_ENABLED"
}
```
