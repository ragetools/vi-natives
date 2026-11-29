---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_TARGET_ACTION_DISABLE_FLAGS

```c
// 0x75691FE93672D757
void _SET_PED_TARGET_ACTION_DISABLE_FLAGS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA880",
 "calls": 57,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,int array): FUN_144be0120 sets/clears one bit per array value in melee component 0x2002a +0x620.., the set SET_PED_TARGET_ACTION_DISABLE_FLAG (0x66E4) sets one bit of; this handler directly follows that one and FLAG < FLAGS < SET_PED_TREAT.."
}
```
