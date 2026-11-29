---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_RANDOM_DAMAGE_ENABLED

```c
// 0xD377B03B40FA2AC5
void _SET_VEHICLE_RANDOM_DAMAGE_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A94300",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_RANDOM_DAMAGE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> thunk 0x143817fb0 writes global byte DAT_148fe68a9 (no entity); reader FUN_143815580 compares a state hash with 0x7D8583AD; mission scripts set 1 at start and 0 at cleanup; bracket PROVIDES_COVER..SET_VEHICLE_REDUCE_GRIP; meaning not read"
}
```
