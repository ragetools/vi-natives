---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TARGETS_OF_TERRITORY

```c
// 0xEA6B439C08E995B1
Entity _GET_TARGETS_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C970",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_TARGETS_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> array view {compound record (142af84b0) +0xb0, ushort count +0xb8, element size 0x24}; 0xA41B returns the count; sorts between GET_SUNSET_TIME and GET_TIMECYCLE_MODIFIER_INDEX; noun a guess"
}
```
