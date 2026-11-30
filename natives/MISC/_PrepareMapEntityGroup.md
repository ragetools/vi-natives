---
ns: MISC
aliases: ["POSTFX_STOP_GROUP"]
confidence: rage.tools estimate low
---
## _PREPARE_MAP_ENTITY_GROUP

```c
// 0x67F1BF9C5E9C0AA1
void _PREPARE_MAP_ENTITY_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0FD70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_PREPARE_MAP_ENTITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "flushes the singleton 14ab730b8 list, selects the group (145854950) and, when non-zero, reapplies each 0xa0-byte entry (141b39130) and sets +0x38; reaches _PIN_MAP_ENTITY and prop visibility group code; one call site"
}
```
