---
ns: MAP
aliases: ["_SET_WANTED_ACTION_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_USE_ISLAND_MAP

```c
// 0xD68498E65D4DEE16
void _SET_USE_ISLAND_MAP(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91810",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_USE_ISLAND_MAP",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores a global byte 0x146c6994c read by one engine function; shared clears it once. Subsystem not visible; named by its place in the wanted-incident run."
}
```
