---
ns: MISC
aliases: ["GET_FIRST_PED_CARRYING_ITEM"]
confidence: rage.tools estimate low
---
## _GET_FIXED_LOCATION_SLOT_DATA

```c
// 0x884A4CF4F8B77332
Entity _GET_FIXED_LOCATION_SLOT_DATA(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1CC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_FIXED_LOCATION_SLOT_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce22d0 takes {location, subindex} (native.cs passes {p0, -1}), gets the content location record (142f04fe0) and walks its +0x50 list of 0x40-byte entries, copying their arrays; returns 2 cells typed Entity. Callees reach entity lookups; noun a guess."
}
```
