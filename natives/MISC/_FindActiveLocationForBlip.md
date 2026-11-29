---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_ACTIVE_LOCATION_FOR_BLIP

```c
// 0xA959FDDA343677C8
Any _FIND_ACTIVE_LOCATION_FOR_BLIP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD0510",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_FIND_ACTIVE_LOCATION_FOR_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip) -> location hash: FUN_142f6a7c0(&out, blip, &extra, 1) walks location table DAT_149e25070 for the location whose blip list (+0x54/+0x58, 0x40-byte entries) holds the blip, with the extra streamed-entity checks of mode 1; returns location and an extra dword in one cell; sorts before 0xF57F (mode 0)"
}
```
