---
ns: ITEMDATABASE
aliases: ["GET_IMPOUND_SLOTS_COUNT"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEMS

```c
// 0xAE754FE0CAE78C11
Any _GET_INSTANCE_ITEMS();
```

## Return value

## Research
```json
{
 "rva": "0x04A836C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; allocates a script array and pushes a handle for every live record of pool DAT_14a922ec8 (same pool as 0x898283EB); gamemodes returns it as type_ED3BC748[] (null -> empty). Sorts before _GET_INTERIOR_DIRT_LEVEL."
}
```
