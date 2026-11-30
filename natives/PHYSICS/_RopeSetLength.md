---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_SET_LENGTH

```c
// 0x1201450B0E4B25BA
void _ROPE_SET_LENGTH(Entity p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04461BA0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_SET_LENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "Rope resolver; 14447f6f0 converts a script point/distance spec and 140a83ca0(rope,int,spec,0) applies it; bankheistprepcartelkidnap passes a 2.0 distance spec and 0 at the end of an anim scene"
}
```
