---
ns: POPULATION
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_POPULATION_REFRESH_AT_COORDS

```c
// 0x8935AEE02C9B7EE4
void _FORCE_POPULATION_REFRESH_AT_COORDS(Vector3 coords, int flags);
```

## Parameters
* **coords**:
* **flags**:

## Research
```json
{
 "rva": "0x04A81730",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "141db7310 stores a request {flags & 3, has coords, coords} in DAT_14a922e30..e98 and sets state 1 (or 2 via 142b2c920 when flag bit 0); scripts call it with a position right before INSTANTLY_FILL_PED_POPULATION and INSTANTLY_FILL_VEHICLE_POPULATION. | third blind reading agrees: _FORCE_POPULATION_REFRESH_AT_COORDS"
}
```
