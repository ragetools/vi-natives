---
ns: INVENTORY
aliases: ["INVENTORY_FILLOUT_ITEM_ENTITIES"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CHANGE_LISTENER_CREATE

```c
// 0xF1FDDA92A0A0FE0D
int _INVENTORY_CHANGE_LISTENER_CREATE(int inventoryId, Any callback1, Any callback2, Any callback3, Any callback4, Any callback5, Any callback6);
```

## Parameters
* **inventoryId**:
* **callback1**:
* **callback2**:
* **callback3**:
* **callback4**:
* **callback5**:
* **callback6**:

## Return value

## Research
```json
{
 "rva": "0x03E893F0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "inventory 140b44d50 + six script delegates (all non-null) registered by 142ed94f0 into a free slot of the 20-entry 0x50-stride table at 0x1498f7920 (143ea65d0, also used by release native 0xBDAD); returns slot or -1. Not an item collection. 'change' guessed; fits Can..Close neighbours | third blind reading agrees: _INVENTORY_CHANGE_LISTENER_REGISTER"
}
```
