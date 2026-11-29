---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _DOES_ENTITY_SUPPORT_OBJECT_JOINTS

```c
// 0x59E344EF18B41429
BOOL _DOES_ENTITY_SUPPORT_OBJECT_JOINTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FE4C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> bool: FUN_14451a340 returns FUN_1407d4330(type byte +0x30) = type == 4 (object); its call site rejects the entity before the joint loop over 0x36281907A619C964 / 0x1E2C169EA3892D5A; sorts after 0xE46A in DISABLE_PLAYER_FIRING..ENABLE_AMBIENT_ROAD_POPULATION"
}
```
