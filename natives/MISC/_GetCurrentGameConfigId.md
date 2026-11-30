---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_CURRENT_GAME_CONFIG_ID

```c
// 0x90AF79FF69428A0E
void _GET_CURRENT_GAME_CONFIG_ID(Any* outId);
```

## Parameters
* **outId**:

## Research
```json
{
 "rva": "0x03C091A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c31410 writes the dword at singleton 0x14aae3b70 +0xd0 to *out. One shared.cs caller uses it next to key 0xBE40DF04 when building header data; meaning of the field is unknown. | third blind reading agrees: _GET_CURRENT_GAME_ID"
}
```
