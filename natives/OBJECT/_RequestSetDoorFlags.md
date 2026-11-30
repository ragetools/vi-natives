---
ns: OBJECT
aliases: ["_REQUEST_DOOR_FLAGS"]
confidence: rage.tools exe-ghidra-medium
---
## _REQUEST_SET_DOOR_FLAGS

```c
// 0x395269F19E3F424E
void _REQUEST_SET_DOOR_FLAGS(Any door, BOOL scripted, int flagsToSet, int flagsMask, int flagsExtra);
```

## Parameters
* **door**:
* **scripted**:
* **flagsToSet**:
* **flagsMask**:
* **flagsExtra**:

## Research
```json
{
 "rva": "0x03CD5FF0",
 "calls": 3174,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Looks up the door (SharedBy33_CloseDoor) and submits a 3-int flag request with priority (bool + 7) via FUN_141360120; 3188 script calls pass _GET_DOOR_FROM_HASH and a door-flags struct, often after _CLEAR_DOOR_FLAGS_REQUEST.",
 "estimate": "OBJECT::_REQUEST_DOOR_FLAGS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among REMOVE_PED_DEFENSIVE_AREA < REMOVE_TARGET < RENDER_SCRIPT_CAMS < REQUEST_META_PED_COMPONENT < REQUEST_DOOR_FLAGS < RESET_GAMEPLAY_CAM_HEADING_AND_PITCH < SET_CAM_ACTIVE_WITH_INTERP < SET_CAM_ACTIVE < SET_CAM_CONTROLS_MINI_MAP_HEADING; door id + bool + 3 ints: FUN_1417ca540 -> FUN_1417ca700 -> FUN_141360120(door, 7+bool, {mask,values,third}, 1) door command que"
}
```
