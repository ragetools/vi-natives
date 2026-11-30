---
ns: WEAPON
aliases: ["_CAN_WEAPON_ITEM_BE_USED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CAN_WEAPON_GUID_ACCEPT_COMPONENT

```c
// 0xD7FA81D97726E299
BOOL _CAN_WEAPON_GUID_ACCEPT_COMPONENT(int weapon_hash, Any* weapon_guid, int component_hash);
```

## Parameters
* **weapon_hash**:
* **weapon_guid**:
* **component_hash**:

## Return value

## Research
```json
{
 "rva": "0x04A7F750",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Script loops over items and tests (id, &guid, item) before a follow-up check; reaches weapon-guid ammo/reload helpers. Exact noun a guess. | third blind reading agrees: _CAN_WEAPON_GUID_HAVE_COMPONENT"
}
```
