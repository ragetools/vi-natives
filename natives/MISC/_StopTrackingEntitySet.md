---
ns: MISC
confidence: rage.tools estimate low
---
## _STOP_TRACKING_ENTITY_SET

```c
// 0x25FB18B92A6F2FE1
void _STOP_TRACKING_ENTITY_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E92660",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_STOP_TRACKING_ENTITY_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the object in list 0x149DC5D20 whose id (+0xBD0C8) matches, calls its virtual destructor and removes it from the list; scripts call it with the id 0x55BA returned, after 0x1447D878(id,0). Must sort after STOP_SCRIPT_TIMER."
}
```
