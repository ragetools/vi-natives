---
ns: PLAYER
aliases: ["_SET_VEHICLE_POOL_RESET_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_TRACKING_SLOT_TABLE_ENABLED

```c
// 0x37108DFD10146EFA
void _SET_TRACKING_SLOT_TABLE_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508F00",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_TRACKING_SLOT_TABLE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450fa50(bool): true numbers 40 slots of 0x490 bytes (0..0x27) once and sets a global flag; false releases each active slot's handle list (FUN_141d10f50) and clears the flag. Heist scripts set 1 after REMOVE_IPL_HASH and 0 on cleanup; table's purpose unknown."
}
```
