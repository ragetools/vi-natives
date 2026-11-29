---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_WATCH_TARGET

```c
// 0xDE0658B8A0336CC0
void _SET_PLAYER_WATCH_TARGET(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508680",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_WATCH_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (record id, struct* target) -> FUN_14450fee0 -> FUN_14282d910: binary-searches the 0x130-byte registry DAT_149e44d98 (lock 0x1478afb28; the table of 0x0E602F844822A017 and 0x4A921D6297615511) and replaces the record's target: type 1 = entity (FUN_140350170), 2 or 3 = coordinates; scripts pass (rec->f_60, {2, coords}); placeholder noun that sorts between SET_PLAYER_VEHICLE_DEFENSE_M"
}
```
