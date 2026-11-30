---
ns: MAP
aliases: ["SET_BLIP_NAME_FROM_TEXT_FILE"]
confidence: rage.tools exe-ghidra-medium
---
## _BLIP_SET_TEXT_BY_HASH

```c
// 0xDDBB343E2839E45E
void _BLIP_SET_TEXT_BY_HASH(int blip, Hash textLabel);
```

## Parameters
* **blip**:
* **textLabel**:

## Research
```json
{
 "rva": "0x044BC690",
 "calls": 461,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "blip lookup then builds a text-label key from the hash and sets it with the setter _BLIP_SET_TEXT uses; 461 calls right after BLIP_ADD_FOR_ENTITY(blip_style_objective) with a label hash; sorts _BLIP_SET_STYLE < x < _BLIP_SET_TEXT",
 "estimate": "MAP::SET_BLIP_NAME_FROM_TEXT_FILE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among BLIP_ADD_MODIFIER < BLIP_ADD_STYLE < BLIP_REMOVE_MODIFIER < BLIP_SET_STYLE < SET_BLIP_NAME_FROM_TEXT_FILE < UILOG_CLEAR_CACHED_OBJECTIVE < CLEAR_GPS_PLAYER_WAYPOINT < CLOSE_ALL_UIAPPS < MAP_ENABLE_REGION_BLIP; "
}
```
