---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_ENABLED

```c
// 0x82C5FC3BCF4C3D2F
void _SET_INSTANCE_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FE80",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle, bool) -> 1415a47d0: pool DAT_14a922ec8 record byte +0x50 = bool when changed; gamemodes calls it with the record handle f_50 then sets flags on f_40"
}
```
