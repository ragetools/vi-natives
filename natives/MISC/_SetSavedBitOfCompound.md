---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SAVED_BIT_OF_COMPOUND

```c
// 0x1BBEB270B8C1C77B
void _SET_SAVED_BIT_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15DD0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SAVED_BIT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "compound record (142afa5f0) bitset +0x60 |= 1<<index, never cleared here; shared calls it when index >= 0, else 0x3DC7(hash, 1) to set all"
}
```
