---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREA_NUM_SPAWN_POINTS

```c
// 0x0915253D05EC4541
unsigned int _GET_SCRIPT_AREA_NUM_SPAWN_POINTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C199F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_AREA_NUM_SPAWN_POINTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: area id -> 145daa520: 144f1f810(area) then extension type 0x93 (144f93d60) -> u16 count +0x10; scripts loop i < this and call 0xF450(area, i, PLAYER_PED_ID, &out) for each entry; entries are 0xE0 bytes holding id +0, flags +4, position +0x30, heading +0x40 (spawn point is a guess); sorts between _GET_SCRIPT_AREA_NAME_HASH and _GET_SCRIPT_AREA_POSITION"
}
```
