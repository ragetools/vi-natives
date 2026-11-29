---
ns: TASK
aliases: ["_GET_ITEM_INTERACTION_ENTITY_FROM_PED"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_ITEM_INTERACTION_PROP_ENTITY

```c
// 0x58EB2497FA5FEFF1
Entity _GET_ITEM_INTERACTION_PROP_ENTITY(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BEEB0",
 "calls": 39,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "FUN_1444f5c60(out, ped, slot): ped item interaction FUN_144f3e9a0; slot 0 returns its item entity (FUN_140a09cc0 -> handle), else searches the list +0x138/+0x140 for an entry with +0xc8 == slot; RDR2 GET_ITEM_INTERACTION_ENTITY_FROM_PED does this but sorts before GET_ITEM_INTERACTION_ITEM_ID, so the GTA VI name sorts PROMPT_PROGRESS < it < STATE; noun a guess"
}
```
