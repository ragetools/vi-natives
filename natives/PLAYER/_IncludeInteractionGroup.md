---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INCLUDE_INTERACTION_GROUP

```c
// 0xD3A9B7AF2AB611C6
void _INCLUDE_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045028E0",
 "calls": 45,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INCLUDE_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group): FUN_144515da0 resolves class 0x6FB75677 (FUN_140fe7230) and clears bit 4 (&0xEF) of group flags +0x148; 0xE8BB sets it; clear-group < clear-child (0x9D69 _INCLUDE_INTERACTION) < set-group (0xE8BB) < set-child (0x5960 _INHIBIT_INTERACTION), the pattern of the bit-1 setters; verb follows that invented family"
}
```
