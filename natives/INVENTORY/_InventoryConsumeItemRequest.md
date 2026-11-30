---
ns: INVENTORY
aliases: ["_INVENTORY_BUY_AWARD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CONSUME_ITEM_REQUEST

```c
// 0xD164F9540BA81328
int _INVENTORY_CONSUME_ITEM_REQUEST(int inventoryId, Any* request);
```

## Parameters
* **inventoryId**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E89B20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "inventory transaction: request type 0xC2C570759322BA5B converted by 141a2c0e0 into a request (vtable 0x14670ed20, default hash 0x43B7248B), validated, executor 141bdfa40 with a thread flag (+0x1448); script returns Global on result 0; noun guessed | third blind reading agrees: _INVENTORY_CONSUME_ITEM"
}
```
