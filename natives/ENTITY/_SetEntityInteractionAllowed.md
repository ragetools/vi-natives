---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ALLOWED

```c
// 0x7B6D151AC33AA2EA
void _SET_ENTITY_INTERACTION_ALLOWED(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C13DF0",
 "calls": 1030,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged from first pass: (Entity, index<4, BOOL, BOOL) -> FUN_141500bb0 on component 0x22 (per-index byte with source bit 2, flag words +0x10/+0x108 picked by p4); the 18 siblings SET_ENTITY_HEALTH..SET_ENTITY_INVINCIBLE are all unnamed and run helpers 143c26a20..143c27310 on components 0x21/0x22, so no sibling fixes the noun; GTA V/RDR2 hold only SET_ENTITY_ICON_* in the bracket"
}
```
