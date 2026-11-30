---
ns: MISC
aliases: ["_TELEMETRY_SET_SESSION_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TELEMETRY_SHOP_ITEM_EQUIPPED

```c
// 0xC6FD3C19A4EC27C8
void _TELEMETRY_SHOP_ITEM_EQUIPPED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB060",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(Guid) builds a player metric 142635730 with hash 0xb6e1deb5 (type 7 of the 1426383b0 family, like 0xEF80 type 9); scripts pass a non-empty Guid from 0x2C6B60F4/0x38C1AF68; noun guessed | third blind reading agrees: _TELEMETRY_SET_ITEM_EQUIPPED"
}
```
