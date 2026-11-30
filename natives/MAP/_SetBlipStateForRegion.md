---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_BLIP_STATE_FOR_REGION

```c
// 0xB055034BCD00FCF6
void _SET_BLIP_STATE_FOR_REGION(Hash p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2A20",
 "calls": 65,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MAP::_SET_BLIP_STATE_FOR_REGION",
 "estimate_confidence": "low",
 "estimate_evidence": "Region-blip manager shared with MAP_ENABLE_REGION_BLIP: adds the id to its hash set or removes it when false; scripts pass small region ids (0x19C20, 0x19C21...) with 1/0"
}
```
