---
ns: OBJECT
aliases: ["_SET_OBJECT_ATTRIBUTE_INT"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_OBJECT_EFFECT_PARAM_INT

```c
// 0x76F4E17736ADDD93
void _SET_OBJECT_EFFECT_PARAM_INT(Entity p0, Hash group, Hash p2, int value);
```

## Parameters
* **p0**:
* **group**:
* **p2**:
* **value**:

## Research
```json
{
 "rva": "0x04C170D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Int twin of 0xF96D/0x95D8: same component and keyed param map, hash-table lookup of group<<32|name, stores the int and marks the entry dirty; one call (smuggler mission) passing a 'mission' hash group",
 "estimate": "OBJECT::_SET_OBJECT_ATTRIBUTE_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, group hash, name hash, int) -> component 144d9fa40, current render-buffer slot (DAT_14abc3b18, 0x1E none), 140fd4780(slot+0xa8, group<<32|name, value, 1); the int twin of 0xF96D (bool) and 0x95D8 (float); the script stores GET_GAME_TIMER under (\"mission\", 0x888E1F12) after the getter 0x04D5 returns 0"
}
```
