---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_LOADING

```c
// 0x9EBFC4FFDE6EFF9F
void _SET_INSTANCE_LOADING(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FED0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_LOADING",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle) -> 1418a2d30: pool DAT_14a922ec8 record, if +0x52 != 1 looks up its GUID in hash map DAT_14a922c10 and starts the load (the 0->1 path of 0xDC18); gamemodes calls it after setting flag 256 and firing callback event 4"
}
```
