---
ns: PLAYER
aliases: ["GET_WANTED_LEVEL_TIME"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_HASH

```c
// 0xC1C129DDC33173A2
Hash _GET_RELATIONSHIP_TIER_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501970",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "binary search of the same registry's sorted 32-byte records (+0x28/+0x30) for key, returns int field 3 (0 if absent); shared.cs exposes it as a simple per-key getter"
}
```
