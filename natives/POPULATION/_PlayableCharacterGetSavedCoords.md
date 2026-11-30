---
ns: POPULATION
confidence: rage.tools estimate low
---
## _PLAYABLE_CHARACTER_GET_SAVED_COORDS

```c
// 0x09A6B5209290F4AF
Entity _PLAYABLE_CHARACTER_GET_SAVED_COORDS(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD35C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "POPULATION::_PLAYABLE_CHARACTER_GET_SAVED_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "pop manager DAT_14a4b9c50: returns vec +0x260 (slot 0) and writes +0x2a0 to the out arg; story000 falls back to 0xD067 when it is zero"
}
```
