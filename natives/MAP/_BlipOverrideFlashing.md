---
ns: MAP
confidence: rage.tools estimate low
---
## _BLIP_OVERRIDE_FLASHING

```c
// 0x432C7F795B63E048
BOOL _BLIP_OVERRIDE_FLASHING(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BC470",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MAP::_BLIP_OVERRIDE_FLASHING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip, bool enable, bool) -> bool; 1444f8a30 -> 1429e9d50 writes the word override at +0xa8; same set/clear wrapper pair; the property is a guess"
}
```
