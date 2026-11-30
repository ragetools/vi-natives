---
ns: VEHICLE
aliases: ["_GET_PLAYER_TRAIN_RIDE_STATE"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_LINKED_VEHICLE_STATE

```c
// 0x9816D9FFE7914407
Hash _GET_PLAYER_LINKED_VEHICLE_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04A97B10",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_PLAYER_LINKED_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "142866920 walks class 0x9060820D records matching player fields +0x105/+0x106, vehicle type 12..14, distance bands 16/6/2 m -> state 0..7; discoverables hides prompts for 6 and 7. Region edge, no window."
}
```
