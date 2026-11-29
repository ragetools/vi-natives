---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_TARGETTABLE

```c
// 0x618BFCE29642D86F
void _SET_ENTITY_TARGETTABLE(Entity p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14EB0",
 "calls": 143,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(Entity, BOOL, int mask) -> void: FUN_141dbf920 enables/disables targeting modes 5..12, 0x16, 0x17, 0x1B, 0x1D per mask bit (mask 0x1FFF = all), and on disable clears the player's current lock-on (mask&3) or other target (mask&0x3C) if it is this entity; used with SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS/_IS_TARGET_PRIORITY; fits the firm bracket but sorts before the listing-guess _SET_ENTITY_THREAT"
}
```
