---
ns: MISC
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER

```c
// 0x3354F168955D6D0C
void _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER(int p0, int p1);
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
 "estimate": "MISC::_UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order (see 3416): sorts after 0x4423 and the content deactivator; code unchanged: {current script, p0, p1} -> 142b00f10, the removal twin of 142b00cc0 used by 0x3416"
}
```
