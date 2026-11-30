---
ns: POPULATION
confidence: rage.tools estimate low
---
## _PLAYABLE_CHARACTER_GET_LAST_COORDS

```c
// 0x42FA75E5B4CCD887
Entity _PLAYABLE_CHARACTER_GET_LAST_COORDS(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3560",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "POPULATION::_PLAYABLE_CHARACTER_GET_LAST_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "pop manager DAT_14a4b9c50: returns vec +0x270 (slot 1) and writes +0x2a4 to the out arg; 0x09A6 is the slot-0 twin (+0x260/+0x2a0); story000 partner placement"
}
```
