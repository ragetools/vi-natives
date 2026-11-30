---
ns: MISC
aliases: ["POI_GET_ADDRESS"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_AREA_INFO

```c
// 0xE7A071149A73631C
BOOL _TRY_GET_LOCATION_AREA_INFO(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92A20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_AREA_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in hashed map 0x1498F81E0 (0x48-byte entries) and fills an out struct (id at +0x18, entry +0x30 at +0x1C, copied sub-records); returns found; shared with 0xA438. Noun guessed."
}
```
