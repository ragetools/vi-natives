---
ns: ENTITY
aliases: ["_0x21B3BCF476A90367"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_PERSONA

```c
// 0x21B3BCF476A90367
void _SET_ENTITY_INTERACTION_PERSONA(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2F50",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_PERSONA",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity component 0x21 (created deferred when missing) int +0x560 = hash, 0 clears it; scripts pass (playerPed, Hash(\"tough\")) in a robbery and 0 at cleanup; noun a guess"
}
```
