---
ns: MISC
aliases: ["_TRY_GET_POI_ENTRANCES"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ENTRANCES

```c
// 0xB4050785364D865A
Entity _TRY_GET_LOCATION_ENTRANCES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92BA0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MISC::_TRY_GET_LOCATION_ENTRANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "Counts (142B16400, map 0x1498F8120) and fetches (142B15AB0) the entry, returning its +8 data as a script array of 0x20-byte elements and setting the found flag; scripts read a 'Destination' then iterate."
}
```
