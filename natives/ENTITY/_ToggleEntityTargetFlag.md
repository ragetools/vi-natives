---
ns: ENTITY
confidence: rage.tools estimate low
---
## _TOGGLE_ENTITY_TARGET_FLAG

```c
// 0x7147E84E70E04AF7
void _TOGGLE_ENTITY_TARGET_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C17840",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_TOGGLE_ENTITY_TARGET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "143c22370: targeting component 0x3b (shared with _SET_ENTITY_TARGETTABLE, SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS; created when BOOL and missing) bit 1 of +0x14 set/cleared with change callback 0x21; a script sets it on a door object, clears on cleanup"
}
```
