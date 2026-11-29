---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_VISIT_COUNT_OF_COMPOUND

```c
// 0xDA0EE192961DB6EA
void _SET_VISIT_COUNT_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C169C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_VISIT_COUNT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, int) -> 142afaa90 stores compound record +0x34; the only caller writes 0x1D8CEC47A52B0F48(c)+1 once (guard flag f_28), a counter; the noun VISIT is a guess; block unordered"
}
```
