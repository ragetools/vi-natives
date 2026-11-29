---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_BLIP_STATE_FOR_REGION

```c
// 0xB055034BCD00FCF6
void _SET_BLIP_STATE_FOR_REGION(unsigned int p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: FUN_141a1b420(id, bool) -> FUN_141a1b450(DAT_147bc7ea0, id, bool): the region-blip manager 0x5B5F uses; scripts pass the small region ids (0x1A556, 0x193FE, 0x18DA0) with 0/1; sorts SET_BLIP_SPRITE < it < _SET_BLIP_TYPE_ENABLED"
}
```
