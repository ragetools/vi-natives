---
ns: MISC
aliases: ["_CLEAR_WORLD_LOCATION_SWAP"]
confidence: rage.tools estimate low
---
## _CLEAR_WORLD_HASH_REMAP

```c
// 0x643DD00429F52E8E
void _CLEAR_WORLD_HASH_REMAP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE620",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_WORLD_HASH_REMAP",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea4e0 erases the hash from map 0x149e25450, the map 0xEDE645B8F66C2A6D inserts (hash a -> hash b); the one call follows 0x480014E54CD33903(id, 0)."
}
```
