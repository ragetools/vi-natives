---
ns: WATER
confidence: rage.tools estimate low
---
## _RESET_AMBIENT_DISTURBANCE_AREAS

```c
// 0x0E67C0FE03F21411
void _RESET_AMBIENT_DISTURBANCE_AREAS();
```

## Research
```json
{
 "rva": "0x04A8D800",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "WATER::_RESET_AMBIENT_DISTURBANCE_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 142e66680 frees array DAT_14a4dc030 and zeroes its count DAT_14a4dc038: the list 0x0DFE90FD03F21411 (_ADD_AMBIENT_DISTURBANCE_AREA, 0x80-byte records) appends to and 0x0DFE70EE03F21411 removes from by id; same 03F21411 id family as the Beaufort-scale and water natives; treasurehunterplane cleanup calls it after 0x0E6AB096(0); noun follows the add native's reader"
}
```
