---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_BLOCKED_CARRY_SLOTS

```c
// 0xB5E624F346D66A30
void _CLEAR_ENTITY_BLOCKED_CARRY_SLOTS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06000",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_BLOCKED_CARRY_SLOTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 1450da490 component 0x21 -> 1440b7ec0 zeroes all three hash slots +0x948/+0x960/+0x978 that 0x33CE fills; called on the same ped (0x6F91CCCA2BDFBA5F(0x4412B40D)) in cleanup"
}
```
