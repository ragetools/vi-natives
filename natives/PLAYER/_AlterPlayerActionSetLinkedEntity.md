---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_LINKED_ENTITY

```c
// 0x88DEDACFB3A4908C
void _ALTER_PLAYER_ACTION_SET_LINKED_ENTITY(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any* p10, Any p11, Any p12, Any p13);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:

## Research
```json
{
 "rva": "0x044FC830",
 "calls": 2,
 "arg_cells": 14,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_LINKED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(target, 8-cell block {entity/coords, offset Vector3, bytes, int}): builds a second target (FUN_14451c450) and copies it into record +0x00 (FUN_1436d74b0 / FUN_1436d8130); script offset (0.55,0.25,-0.25); 0xBFA8 clears the same block"
}
```
