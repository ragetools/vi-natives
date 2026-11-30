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
 "estimate_evidence": "143c1b820 resolves a non-type-3 entity, takes its law record map (lock 1492c73e8) and runs 142af0c70 for the faction and each child faction (_IS_FACTION_OF_TYPE table +0x40/+0x48); one call passes \"law\"."
}
```
