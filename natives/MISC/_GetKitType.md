---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_KIT_TYPE

```c
// 0x8AF34C79C135154E
int _GET_KIT_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E863F0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_KIT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kit -> 143e4b130: kit lookup, 143e4b1a0 list, returns its first value; callers switch on it (enum)"
}
```
