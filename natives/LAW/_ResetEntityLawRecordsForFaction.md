---
ns: LAW
confidence: rage.tools estimate low
---
## _RESET_ENTITY_LAW_RECORDS_FOR_FACTION

```c
// 0x26641DC33E7A3E2C
void _RESET_ENTITY_LAW_RECORDS_FOR_FACTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1B3A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_RESET_ENTITY_LAW_RECORDS_FOR_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, faction hash): 143c1b820 -> 142af59c0(entity type byte +0x30, ECS id +0x9c, hash), beside the absolve helpers 142af4e00/142af4f50; one call with law 0x11CA4541 before state 2; exact effect not traced"
}
```
