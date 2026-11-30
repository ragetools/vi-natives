---
ns: UILOG
aliases: ["_UILOG_CLEAR_CACHED_OBJECTIVE"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_CACHED_OBJECTIVE

```c
// 0xD884BE07200F2BE8
void _CLEAR_CACHED_OBJECTIVE();
```

## Research
```json
{
 "rva": "0x044BC7A0",
 "calls": 2893,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "clears the cached objective byte +0x130 of the UILOG object (shared with UILOG_SET_CACHED_OBJECTIVE/CLEAR_GPS_PLAYER_WAYPOINT) and notifies the binding; 2893 calls; the script dump's UILOG_CLEAR_CACHED_OBJECTIVE breaks the order, so the command name lacks the prefix",
 "estimate": "UILOG::_UILOG_CLEAR_CACHED_OBJECTIVE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among BLIP_ADD_MODIFIER < BLIP_ADD_STYLE < BLIP_REMOVE_MODIFIER < BLIP_SET_STYLE < UILOG_CLEAR_CACHED_OBJECTIVE < CLEAR_GPS_PLAYER_WAYPOINT < CLOSE_ALL_UIAPPS < MAP_ENABLE_REGION_BLIP < ADD_COVER_POINT; "
}
```
