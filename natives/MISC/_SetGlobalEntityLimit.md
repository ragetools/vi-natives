---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_GLOBAL_ENTITY_LIMIT

```c
// 0x2C292C22B1BE19CE
void _SET_GLOBAL_ENTITY_LIMIT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FA50",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_GLOBAL_ENTITY_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(int): global 146bce960 = min(n,256), or the default 24 when negative; airportheistarmouredtruck sets 32 after _0xEF835089D65467A5(32) and -1 on cleanup; 0xCFC7 sets the same global to 32/default."
}
```
