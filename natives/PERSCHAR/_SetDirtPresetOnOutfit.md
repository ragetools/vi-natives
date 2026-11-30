---
ns: PERSCHAR
aliases: ["SET_DISPATCH_CONFIG_DATA"]
confidence: rage.tools estimate low
---
## _SET_DIRT_PRESET_ON_OUTFIT

```c
// 0xC564DBE7301F124C
BOOL _SET_DIRT_PRESET_ON_OUTFIT(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E903E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_SET_DIRT_PRESET_ON_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "needs handle != -1 and preset < 300; resolves the hash to an archetype, reads its +0x294 bit 2, looks a float up in the table the PERSCHAR dirt natives use (143e45f90) and applies it to the handle via 142778a70; true when found; only a native.cs wrapper calls it"
}
```
