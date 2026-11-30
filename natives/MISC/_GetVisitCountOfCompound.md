---
ns: MISC
aliases: ["_GET_WIN_COUNT_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_VISIT_COUNT_OF_COMPOUND

```c
// 0x1D8CEC47A52B0F48
Hash _GET_VISIT_COUNT_OF_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0CC90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_VISIT_COUNT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash) -> uint +0x34 of the compound record. Scripts read it, write n+1 back through 0xDA0EE192 once per activation, and use it as a System.Random seed and n % 3 variation. Noun a guess."
}
```
