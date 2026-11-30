---
ns: MISC
aliases: ["_UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER"]
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER_BY_HASH

```c
// 0x3354F168955D6D0C
void _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER_BY_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A980",
 "calls": 1275,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1c310: builds {p0, current script, trigger} and calls 142b00f10, the removal twin of 0x3416's registration; scripts call (0, hash) for each hash they registered with 0x3416."
}
```
