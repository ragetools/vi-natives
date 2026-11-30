---
ns: MAP
aliases: ["_BLIP_SET_COORDS_AND_STYLE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _BLIP_SET_ATTACHED_ENTITY

```c
// 0x62918CED7CBC0752
Blip _BLIP_SET_ATTACHED_ENTITY(Blip blip, Entity p1, Hash style, int p3, BOOL p4);
```

## Parameters
* **blip**:
* **p1**:
* **style**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044BC5B0",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "Validates the hash, resolves the blip and the entity, rebinds the blip tracker to the entity (or its position when none) and reapplies it via 1429e99e0, returning the possibly new blip handle; scripts pass (blip, entity, 0x48C76438, 0, 1) after SET_BLIP_SCALE. | adjudicated (B)"
}
```
