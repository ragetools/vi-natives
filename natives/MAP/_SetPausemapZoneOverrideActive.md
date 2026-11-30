---
ns: MAP
aliases: ["_SET_PAUSEMAP_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_PAUSEMAP_ZONE_OVERRIDE_ACTIVE

```c
// 0x93987664031AED3F
void _SET_PAUSEMAP_ZONE_OVERRIDE_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C38B0",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_PAUSEMAP_ZONE_OVERRIDE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444edc40: radar/map singleton FUN_14178a960 (shared with SET_MINIMAP_HIDE_FOW, _CLEAR_PAUSEMAP_COORDS) byte +0x486; set 1 with _SET_MINIMAP_ZONE(void) inside a jet interior, 0 with zone reset"
}
```
