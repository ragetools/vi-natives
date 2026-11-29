---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_BLIP_TYPE_ENABLED

```c
// 0xF2E464A4CC623307
void _SET_BLIP_TYPE_ENABLED(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2B70",
 "calls": 160,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MAP::_SET_BLIP_TYPE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444ef100(hash, bool) -> FUN_14225fcc0(DAT_1474f8b28, hash, bool): swiss table of 0x90-byte entries, sets an enabled byte; literals restrictedarea, wanted; sorts after SET_BLIP_SPRITE (the _SET_MINIMAP_ZONE guess after it is out of order); noun unconfirmed"
}
```
