---
ns: MISC
confidence: rage.tools estimate low
---
## _REENABLE_SCRIPT_AREA

```c
// 0x6C8431D01F4F5EDA
void _REENABLE_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A170",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REENABLE_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1406d6d00: removes the area id from set DAT_14751aa70 that 0xED7D adds to; scripts: if (!p1) 6C84(area) else ED7D(area); sorts before the 0x3416/0x9347 REGISTER_ names"
}
```
