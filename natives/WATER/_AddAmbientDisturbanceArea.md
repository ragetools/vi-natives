---
ns: WATER
confidence: rage.tools estimate low
---
## _ADD_AMBIENT_DISTURBANCE_AREA

```c
// 0x0DFE90FD03F21411
unsigned int _ADD_AMBIENT_DISTURBANCE_AREA(int p0, Any p1, Any p2, Any p3, Any p4, Entity p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04A7E310",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "WATER::_ADD_AMBIENT_DISTURBANCE_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (7-cell struct: type, position, 1.0 and 6.0 at +0x1C/+0x20) -> id: 144abe050 copies the struct, 142e66350 gives it id ++DAT_147c820f0, 142e66370 appends it (0x80 bytes) to array DAT_14a4dc030; removed by id by 0x0DFE70EE03F21411 (REMOVE_ bracket); hightechfishing adds one after ADD_EXPLOSION; id family 03F21411 also has resets 0x0E67C0FE and 0x0FFFA096, used next to SET_RANDOM_BOAT"
}
```
