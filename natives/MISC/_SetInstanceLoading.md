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
 "estimate_evidence": "confidence:low: (instance handle) -> 1418a2d30: pool DAT_14a922ec8 record -> 1418a2d80(rec, 1), the routine 0xDC18's 0->1 transition calls with 0; gamemodes calls it while _GET_INSTANCE_ITEM_IS_LOADED is false (sets its flag 256, callback state 4); word guessed"
}
```
