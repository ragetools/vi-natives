---
ns: MISC
confidence: rage.tools estimate low
---
## _INIT_SUB_PARAMS_WITH_DEFAULTS

```c
// 0x516368F76EA0F2D6
void _INIT_SUB_PARAMS_WITH_DEFAULTS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0D5A0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_INIT_SUB_PARAMS_WITH_DEFAULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&struct) void via 143c2cda0 (Ghidra I/O error, retried): called on a freshly zeroed nested struct type_EDF94EC93672139A before scripts set its +8 kind (4 or 9) and flag bits, and before 0x899A on the parent; sorts after 0x899A"
}
```
