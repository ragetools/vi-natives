---
ns: INVENTORY
aliases: ["_INVENTORY_LOOKUP_ITEM_STATS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_IS_ITEM_KIT_ENTRY_AT_INDEX

```c
// 0x0B88DA9E042A8057
BOOL _INVENTORY_IS_ITEM_KIT_ENTRY_AT_INDEX(int inventory, int guid, int index, Any* key, Any* flags_a, Any* flags_b);
```

## Parameters
* **inventory**:
* **guid**:
* **index**:
* **key**:
* **flags_a**:
* **flags_b**:

## Return value

## Research
```json
{
 "rva": "0x03E8AAB0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "Kind 5/6 item, index < entry count (+0x2c), reads 12-byte entry (key plus two flag ints) to three outs. Scripts then validate the key with ITEMDATABASE_IS_KEY_VALID and test flag bit 2. | third blind reading agrees: _INVENTORY_IS_ITEM_KIT_GET_ENTRY"
}
```
