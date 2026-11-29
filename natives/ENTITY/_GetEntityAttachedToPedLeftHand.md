---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ATTACHED_TO_PED_LEFT_HAND

```c
// 0xECDA45FE2912BC38
Entity _GET_ENTITY_ATTACHED_TO_PED_LEFT_HAND(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09920",
 "calls": 223,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "ped (FUN_14526e340) -> entity at attach slot 0xC9843C43 = human_left_hand (text table) through the slot view FUN_144f3ef00 / FUN_1400b2e00, the view shipped _GET_ENTITY_ATTACHED_AT_SLOT (198C, just before) takes a slot argument for; bracket _GET_ENTITY_ATTACHED_AT_SLOT..GET_ENTITY_ATTACHED_TO forces GET_ENTITY_ATTACHED_ followed by AT_S..TO; the first pass guessed PED_BACK"
}
```
