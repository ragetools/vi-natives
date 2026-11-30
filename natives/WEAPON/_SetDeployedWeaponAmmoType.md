---
ns: WEAPON
aliases: ["_SET_DEPLOYED_WEAPON_AMMO"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_DEPLOYED_WEAPON_AMMO_TYPE

```c
// 0xDE70272384A816A7
BOOL _SET_DEPLOYED_WEAPON_AMMO_TYPE(Object weaponObject, Hash ammoType);
```

## Parameters
* **weaponObject**:
* **ammoType**:

## Return value

## Research
```json
{
 "rva": "0x04A8EE30",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(weapon object,hash)->bool: weapon component, 141017ef0 maps the hash to an ammo-table index and selects it, then _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT-shared read compared to the arg; paired with the index variant 0x2EC7 on the same object.",
 "estimate": "WEAPON::_SET_DEPLOYED_WEAPON_AMMO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon object, int) -> bool: same weapon component, 141017ef0(comp, n) then 141154cf0(+0x14, +0x28) result == n; called with 0 together with 0x2EC7 on the placed rifle; see 0x2EC7 for the order conflict"
}
```
