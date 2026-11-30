---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_ESTATES

```c
// 0xB735284B7A23BA3C
Any _GET_ALL_ESTATES(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445DA50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_ESTATES",
 "estimate_confidence": "low",
 "estimate_evidence": "(kind & 0x1f, bool) -> script u32 array built via thread service 0xfb9ed3d410edb0d9 and estate enumerator 142b23ac0; scripts call (0,0) and iterate the hashes; noun guessed"
}
```
