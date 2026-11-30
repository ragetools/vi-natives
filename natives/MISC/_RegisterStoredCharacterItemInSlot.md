---
ns: MISC
aliases: ["_PUT_PERSCHAR_SLOT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REGISTER_STORED_CHARACTER_ITEM_IN_SLOT

```c
// 0x0FE70805F79483CA
BOOL _REGISTER_STORED_CHARACTER_ITEM_IN_SLOT(Hash character, int item, int slot);
```

## Parameters
* **character**:
* **item**:
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x03E8ED30",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Finds the character row, requires item!=0 and slot<=0x16, scans entries for the item and frees them; used right after clearing the slot and next to GET_STORED_CHARACTER_ITEM_IN_SLOT as (char,item,slot). | third blind reading agrees: _REGISTER_PERSCHAR_STORED_ITEM_IN_SLOT"
}
```
