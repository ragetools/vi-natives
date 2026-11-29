---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_SPORTS_PED_FLAG

```c
// 0xE56DFA02B0C7B1A4
void _SET_SPORTS_PED_FLAG(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A91450",
 "calls": 26,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, bit, bool) -> ped component 0x20043 (14282f270 creates it), 142dadcb0 sets/clears that bit of the array at +0x5c; the same component's object slot (0x1782B2A3176DB5F1) releases a 0x351391B1 \"sports\" entry; callers pass bit 3 with 1/0 in the sports framework; sorts after 0x96FB48A4A6113751"
}
```
