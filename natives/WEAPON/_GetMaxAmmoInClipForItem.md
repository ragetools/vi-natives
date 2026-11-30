---
ns: WEAPON
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_MAX_AMMO_IN_CLIP_FOR_ITEM

```c
// 0x27D6B757C9F687D8
BOOL _GET_MAX_AMMO_IN_CLIP_FOR_ITEM(int weaponItem, int* outAmmo);
```

## Parameters
* **weaponItem**:
* **outAmmo**:

## Return value

## Research
```json
{
 "rva": "0x04A841C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Weapon item table DAT_14a922f88: builds the item's component list (145220bc0), takes its weapon hash and calls the _GET_MAX_AMMO_IN_CLIP_WITH_COMPONENTS routine 144ab0db0, writing the count through the out int; true on success. | adjudicated (A)"
}
```
