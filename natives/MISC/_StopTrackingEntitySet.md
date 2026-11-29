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
 "estimate_evidence": "confidence:low: (id): 143909280 finds the DAT_149dc5d20 object whose +0xbd0c8 equals id, calls its virtual destructor and removes it; pair of 0x55BA; it sorts after STOP_SCRIPT_TIMER while 0x55BA sorts before START_SCRIPT_TIMER, so the two cannot share one noun"
}
```
