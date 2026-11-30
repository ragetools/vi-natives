---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_STANDALONE_INTERACTION_FROM_STRUCT

```c
// 0x2B0F9CBA8D1367CD
int _REGISTER_STANDALONE_INTERACTION_FROM_STRUCT(Any p0, Any p1, Any p2, Any p3, Any* p4, Any p5, Any p6, Any p7, Any* p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any* p16, Any p17, Any p18, Any p19, Any* p20, int p21);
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
* **p14**:
* **p15**:
* **p16**:
* **p17**:
* **p18**:
* **p19**:
* **p20**:
* **p21**:

## Return value

## Research
```json
{
 "rva": "0x04505020",
 "calls": 9,
 "arg_cells": 22,
 "return_cells": 1,
 "evidence": "(22-cell struct) -> handle: FUN_144513ad0 unpacks vectors and flags from the struct and calls FUN_1445137e0, the creator _REGISTER_STANDALONE_INTERACTION (FUN_144513750, 11 cells) calls; it resolves a group from field +0x44 when +0x48 is 0 (FUN_141aef380/FUN_1436d2fa0, attached by FUN_144513bd0) and registers field +0x40 (FUN_1459ed7c0); the struct form sorts just before the 11-cell form, as _REGI"
}
```
