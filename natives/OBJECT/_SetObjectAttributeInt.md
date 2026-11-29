---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_ATTRIBUTE_INT

```c
// 0x76F4E17736ADDD93
void _SET_OBJECT_ATTRIBUTE_INT(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C170D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_ATTRIBUTE_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, group hash, name hash, int) -> component 144d9fa40, current render-buffer slot (DAT_14abc3b18, 0x1E none), 140fd4780(slot+0xa8, group<<32|name, value, 1); the int twin of 0xF96D (bool) and 0x95D8 (float); the script stores GET_GAME_TIMER under (\"mission\", 0x888E1F12) after the getter 0x04D5 returns 0"
}
```
