---
ns: MISC
aliases: ["_GET_UI_BLIP_STYLE_FOR_LOCATION"]
confidence: rage.tools estimate low
---
## _GET_STORE_LOCATION_STATUS

```c
// 0x9F423A432B425A7F
Hash _GET_STORE_LOCATION_STATUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD33E0",
 "calls": 39,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STORE_LOCATION_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "Same location map as 0xF3D1; FUN_1455b8f30(record,&out) fills a flag word; scripts test bits 0x1000/0x2000/0x20000 for literal bar/barber locations before running content."
}
```
