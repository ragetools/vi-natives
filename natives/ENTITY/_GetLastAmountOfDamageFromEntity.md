---
ns: ENTITY
aliases: ["_GET_LAST_DAMAGE_DEALT_BY_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_LAST_AMOUNT_OF_DAMAGE_FROM_ENTITY

```c
// 0x0B9CD4714F596CF2
float _GET_LAST_AMOUNT_OF_DAMAGE_FROM_ENTITY(Entity p0, Entity damager, Hash* outWeaponHash);
```

## Parameters
* **p0**:
* **damager**:
* **outWeaponHash**:

## Return value

## Research
```json
{
 "rva": "0x03C0B430",
 "calls": 15,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Victim's damage component (shared with _GET_ENTITY_DAMAGE_FROM_ENTITY etc.): walks its 0x58-byte damage records back from the newest for the damager, returns the damage amount and writes the weapon hash. Scripts test > 0 and pass the weapon to GET_WEAPONTYPE_GROUP.",
 "estimate": "ENTITY::_GET_LAST_DAMAGE_DEALT_BY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (victim, attacker, &weapon) -> float via 14185a9e0: victim damage component 1451e6790, the attacker's record (14185aac0) gives the damage and writes the weapon hash; scripts test > 0 and pass the weapon to GET_WEAPONTYPE_GROUP"
}
```
