---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_PED_BEEN_ALERTED

```c
// 0x57EBCFE1329660B8
BOOL _HAS_PED_BEEN_ALERTED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCEE60",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_PED_BEEN_ALERTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component FUN_144fa1860 byte +0xe4d bit 4; scripts delete the ped when false and unblock its events when true; noun is a guess, sorts before _HAS_PED_BEEN_SHOVED_RECENTLY"
}
```
