---
ns: MISC
aliases: ["_GET_ENTRIES_OF_LOCATION"]
confidence: rage.tools estimate low
---
## _GET_FIXED_LOCATION_SLOT_ENTRIES

```c
// 0xE903678CC2989C3D
Any _GET_FIXED_LOCATION_SLOT_ENTRIES(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1D20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_FIXED_LOCATION_SLOT_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce20f0: content location {id, sub} record (+0x90 or sub-entry), builds a script array (type 0xFB9ED3D410EDB0D9) from its 0x28-byte list, value +0x20 of each; scripts test Length >= 1 and iterate the hashes."
}
```
