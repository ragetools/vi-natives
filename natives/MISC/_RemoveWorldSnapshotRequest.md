---
ns: MISC
aliases: ["_REMOVE_VISIT_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _REMOVE_WORLD_SNAPSHOT_REQUEST

```c
// 0x5B04A4E43A3A5641
void _REMOVE_WORLD_SNAPSHOT_REQUEST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11740",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_WORLD_SNAPSHOT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the compound record (0x147bd1c80); if +0x28 == id zeroes +0x28/+0x2c and posts compound event 2; the one call precedes _DELETE_SNAPSHOT_OF_COMPOUND with the same arguments."
}
```
