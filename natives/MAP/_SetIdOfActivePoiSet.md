---
ns: MAP
aliases: ["SET_GRAVITY_LEVEL"]
confidence: rage.tools estimate low
---
## _SET_ID_OF_ACTIVE_POI_SET

```c
// 0x469B4D7149A5CD26
void _SET_ID_OF_ACTIVE_POI_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E907E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_ID_OF_ACTIVE_POI_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "143e962f0 stores the int in 0x1498f8044 inside the POI manager block that 0xDB55/0xCB69 use; gamemodes passes its current mode field after a callback; nothing seen reads it",
 "scripthook_vi_guess": "SET_GRAVITY_LEVEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
