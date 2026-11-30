---
ns: MISC
aliases: ["_GET_NUM_DATA_GROUPS"]
confidence: rage.tools estimate low
---
## _GET_NUM_LOCATION_TRAITS

```c
// 0x62AEE2205EAFFC15
Hash _GET_NUM_LOCATION_TRAITS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500860",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUM_LOCATION_TRAITS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517520 looks the key up in the hashed registry at FUN_1419f8490 (same table code as _GET_PARTNER_PLAYER_CHARACTER_HASH) and returns the u16 count of the record; shared.cs uses the result as a loop count for a per-index getter"
}
```
