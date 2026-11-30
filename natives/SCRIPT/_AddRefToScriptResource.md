---
ns: SCRIPT
aliases: ["PLAYER_RELEASE_CONTROL_LOCK"]
confidence: rage.tools estimate low
---
## _ADD_REF_TO_SCRIPT_RESOURCE

```c
// 0x93E73E756813D1D1
void _ADD_REF_TO_SCRIPT_RESOURCE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FC080",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_ADD_REF_TO_SCRIPT_RESOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_140de89e0 finds the entry with this id in table 0x147bc4e38 (count 0x147bc4e34, 24-byte entries) and increments its counter at +8; one script call right after caching a weak reference keyed by the id."
}
```
