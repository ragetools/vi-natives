---
ns: MISC
aliases: ["_REGISTER_TRACKED_DATA_RECORD"]
confidence: rage.tools estimate low
---
## _REGISTER_WORLD_TRIGGER_FROM_STRUCT

```c
// 0x0E602F844822A017
Hash _REGISTER_WORLD_TRIGGER_FROM_STRUCT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04505310",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_REGISTER_WORLD_TRIGGER_FROM_STRUCT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145a7d590 builds the kind-4 entity descriptor from struct f_0 (or coords f_10), reads radius f_20, int f_24, flags f_28/f_30, float f_2C, creates a 0x130-byte record in 0x149e44d98 and returns its id."
}
```
