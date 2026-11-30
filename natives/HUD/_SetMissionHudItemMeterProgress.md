---
ns: HUD
aliases: ["_SET_MISSION_HUD_ALPHA"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_MISSION_HUD_ITEM_METER_PROGRESS

```c
// 0x2393355D4F340732
void _SET_MISSION_HUD_ITEM_METER_PROGRESS(float progress);
```

## Parameters
* **progress**:

## Research
```json
{
 "rva": "0x044CD690",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> 1444cf480 -> 1422de660 -> 142396150 mission HUD model float +0x158 (binding +0); bankheist passes 1.0 at start and then 1 - elapsed/duration each update, i.e. a remaining-time meter fraction. | blind second reading: _SET_MISSION_HUD_ITEM_PROGRESS"
}
```
