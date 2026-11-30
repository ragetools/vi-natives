---
ns: MISC
aliases: ["_GET_TARGETS_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_TARGETS_OF_COMPOUND

```c
// 0xEA6B439C08E995B1
Entity _GET_TARGETS_OF_COMPOUND(int p0);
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
 "estimate": "MISC::_GET_TARGETS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash) -> 2-cell array view {pointer +0xb0, ushort count +0xb8, element size 0x24} of the compound record (shared with _GET_COMPOUND_NUM_COMPLETED_TASKS). Scripts loop over its count; 0xA41B returns the same count."
}
```
