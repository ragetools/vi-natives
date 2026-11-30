---
ns: MAP
aliases: ["_CLEAR_BLIPS_FOR_REGION"]
confidence: rage.tools estimate low
---
## _SET_REGION_BLIP_DISABLED

```c
// 0x5B5F6F49EEC1A08B
void _SET_REGION_BLIP_DISABLED(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BCFB0",
 "calls": 34,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_REGION_BLIP_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "swiss-table lookup by int id in the manager shared with MAP_ENABLE_REGION_BLIP (+0xa8 count, +0xb0 slots); scripts pass ids like 97400 then call their own clean-up with the same id"
}
```
