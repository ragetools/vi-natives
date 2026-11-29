---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_PAUSEMAP_DISABLED

```c
// 0x93987664031AED3F
void _SET_PAUSEMAP_DISABLED(BOOL p0);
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
 "estimate": "MAP::_SET_PAUSEMAP_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_1444edc40: radar/map singleton (getter FUN_14178a960 = DAT_1474fc260, shared with RESET_MINIMAP_FOW, SET_MINIMAP_HIDE_FOW, _SET_PAUSEMAP_COORDS_WITH_RADIUS) byte +0x486; set to 1 with zone hash \"void\" via 0x439336FF, cleared beside 0xA880E58B (zone reset to 0x9099ABE4); what the flag does is a guess"
}
```
