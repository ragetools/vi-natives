---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_CHECK_PED_TRACKED_EVENTS_FROM_PED

```c
// 0x700BCB9543335057
BOOL _EVENT_CHECK_PED_TRACKED_EVENTS_FROM_PED(Entity p0, Entity p1, int p2, Any* p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03C08280",
 "calls": 249,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "same bracket; (ped, otherPed, typeMask, int* outMask, bool) -> bool: same walk over the +0xc08 tracker as 210599 but ORs every matching type bit into *outMask (FUN_143c32d00); sorts after 210599 ('_' below 'S')"
}
```
