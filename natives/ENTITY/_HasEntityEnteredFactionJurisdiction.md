---
ns: ENTITY
confidence: rage.tools estimate low
---
## _HAS_ENTITY_ENTERED_FACTION_JURISDICTION

```c
// 0x723168B594433AC4
BOOL _HAS_ENTITY_ENTERED_FACTION_JURISDICTION(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0D3C0",
 "calls": 53,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_HAS_ENTITY_ENTERED_FACTION_JURISDICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, faction hash, bool usePosition): resolves entity and optional position, then 14037dc10(faction, ecs id, 0x1ffff, pos) over the law component 144fc04a0 and the faction record 140c5f790 (list +0x40/+0x48); 48 of 53 calls pass faction \"law\" 0x11CA4541 with PLAYER_PED_ID next to GET_PLAYER_WANTED_LEVEL<=0 and 0x81FC(coords, law); exact predicate unread (decompiler fails); must"
}
```
