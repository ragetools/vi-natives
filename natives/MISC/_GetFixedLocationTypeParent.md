---
ns: MISC
aliases: ["_GET_ENTRY_HASH_FOR_LOCATION"]
confidence: rage.tools estimate low
---
## _GET_FIXED_LOCATION_TYPE_PARENT

```c
// 0xAB054F7E44472D20
int _GET_FIXED_LOCATION_TYPE_PARENT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1D70",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_FIXED_LOCATION_TYPE_PARENT",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce20c0 returns field +0x88 of the content location record (142f04fe0), 0 when none; gamemodes compares the result with another location id and with 0. Meaning of the field unresolved."
}
```
