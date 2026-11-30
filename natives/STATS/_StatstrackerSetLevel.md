---
ns: STATS
aliases: ["_STATS_SERVICE_SET_LEVEL"]
confidence: rage.tools estimate low
---
## _STATSTRACKER_SET_LEVEL

```c
// 0xA515C2FD7B30A88F
void _STATSTRACKER_SET_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464DD0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATSTRACKER_SET_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(int) -> 145e51940 -> 1409b15d0 posts message {u32 value, byte 1} to the 0x14a922f98 queue; shared.cs calls it only when p0->f_138 changes, then stores the new level"
}
```
