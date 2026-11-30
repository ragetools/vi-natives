---
ns: PERSCHAR
aliases: ["_RESET_SPECIFIC_PERSCHAR_DIRT_ZONE"]
confidence: rage.tools exe-ghidra-medium
---
## _RESET_SPECIFIC_PERSCHAR_DIRT_ZONE_BY_HASH

```c
// 0x1BEBB141206D576B
void _RESET_SPECIFIC_PERSCHAR_DIRT_ZONE_BY_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FA30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Finds the perschar record and one zone of the peddirt table, removes its decals and resets the zone timer; the list form 0x4A36 follows it in the layout, and a bare ..._ZONE would sort after ..._ZONES, so the single form takes a suffix."
}
```
