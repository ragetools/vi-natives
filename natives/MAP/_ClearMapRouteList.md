---
ns: MAP
aliases: ["_CLEAR_LAW_RESPONSE_OVERRIDE"]
confidence: rage.tools estimate low
---
## _CLEAR_MAP_ROUTE_LIST

```c
// 0xD5D7B19505934E00
void _CLEAR_MAP_ROUTE_LIST();
```

## Research
```json
{
 "rva": "0x03E83070",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MAP::_CLEAR_MAP_ROUTE_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "() resets list head 0x1498f80b8 to its inline default; scripts call it right after CLEAR_GPS_PLAYER_WAYPOINT/_CLEAR_PAUSEMAP_COORDS and after location flag resets; bracket CLEAR_AREA..CLEAR_OVERRIDE_WEATHER"
}
```
