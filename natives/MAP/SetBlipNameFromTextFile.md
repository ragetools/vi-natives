---
ns: MAP
confidence: rage.tools estimate medium
---
## SET_BLIP_NAME_FROM_TEXT_FILE

```c
// 0xDDBB343E2839E45E
void SET_BLIP_NAME_FROM_TEXT_FILE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BC690",
 "calls": 461,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MAP::SET_BLIP_NAME_FROM_TEXT_FILE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among BLIP_ADD_MODIFIER < BLIP_ADD_STYLE < BLIP_REMOVE_MODIFIER < BLIP_SET_STYLE < SET_BLIP_NAME_FROM_TEXT_FILE < UILOG_CLEAR_CACHED_OBJECTIVE < CLEAR_GPS_PLAYER_WAYPOINT < CLOSE_ALL_UIAPPS < MAP_ENABLE_REGION_BLIP; "
}
```
