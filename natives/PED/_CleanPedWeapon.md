---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAN_PED_WEAPON

```c
// 0x3F2BDF2ECE34FAD6
void _CLEAN_PED_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC76A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAN_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144beec70: component 144eda820, entity handle +0x18 (145ebef30) -> 141215fe0(entity, 2) and 1415267d0(id, 0, 0); kept from the earlier estimate, the entity and the effect are not identified; bracket CHANGE_PED_STAMINA..CLEAR_ALL"
}
```
