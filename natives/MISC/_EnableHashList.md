---
ns: MISC
aliases: ["_SET_OBJECT_TYPES_ENABLED"]
confidence: rage.tools estimate low
---
## _ENABLE_HASH_LIST

```c
// 0x3A5FF20611E0852E
void _ENABLE_HASH_LIST(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17750",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ENABLE_HASH_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a script hash array span and an int; for each hash calls 14293f820(manager DAT_14aae3828, hash, mask, enabled=1); gamemodes passes one hash with mask 1/2; 0x95B2 is the enabled=0 twin; what the hashes name is unknown"
}
```
