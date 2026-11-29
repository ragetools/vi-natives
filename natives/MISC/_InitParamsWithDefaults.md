---
ns: MISC
confidence: rage.tools estimate low
---
## _INIT_PARAMS_WITH_DEFAULTS

```c
// 0x899A7A8AEDA43CE7
void _INIT_PARAMS_WITH_DEFAULTS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0D550",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_INIT_PARAMS_WITH_DEFAULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&struct) void: 143c2d290 fills the script object from engine defaults 142a7cff0 (+8 = 0, bytes +0xc/+0xd, +0x10, +0x18, flag bits +0x20); native.cs calls it in a constructor that first sets 7.0, 4.0, 200.0 and \"color_red\" 0x333FC632 and runs 0x5163 on the nested struct; subsystem unknown"
}
```
