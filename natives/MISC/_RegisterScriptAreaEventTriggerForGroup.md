---
ns: MISC
aliases: ["_REGISTER_TAGGED_AREA_ALLOWANCE_FOR_GROUP"]
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_AREA_EVENT_TRIGGER_FOR_GROUP

```c
// 0x9347F6ECD4C10884
void _REGISTER_SCRIPT_AREA_EVENT_TRIGGER_FOR_GROUP(int p0, int p1, float p2, int p3, float p4, float p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C1A240",
 "calls": 687,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "MISC::_REGISTER_SCRIPT_AREA_EVENT_TRIGGER_FOR_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1dea0: manager 0x9c gets a hash-list entry {requester, group, tag, floats}; scripts pass (this script, Hash(\"player\") or another group, 0, tag set by 0x8077, -1, -1, 0); 0x3CC4 removes by requester."
}
```
