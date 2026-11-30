---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_BLIP_LABEL"]
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_LABEL

```c
// 0x90AC4FB7C2836E4D
void _CLEAR_ENTITY_INTERACTION_LABEL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06160",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity): zeroes +0xb64 of the same +0x1e0 extension as 0x1EF2. Scripts call it on door objects (_GET_OBJECT_FROM_DOOR_HASH) when an intro ends. Noun is a guess."
}
```
