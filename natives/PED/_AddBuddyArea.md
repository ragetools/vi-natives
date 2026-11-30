---
ns: PED
aliases: ["_ADD_AREA_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _ADD_BUDDY_AREA

```c
// 0x45E5B9B501DFA9A8
void _ADD_BUDDY_AREA(Ped p0, Any* area);
```

## Parameters
* **p0**:
* **area**:

## Research
```json
{
 "rva": "0x03CCD530",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143ceb0d0: ped component via the getter SET_BUDDY_STATE also uses (+0x9c), appends a 0x30-byte record {two vectors, radius +0x20, min/max z +0x24/+0x28, flags &7}; scripts pass _GET_PARTNER_PED and a script-area-sized struct. | blind second reading: _ADD_BUDDY_AREA_RULE"
}
```
