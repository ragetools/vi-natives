---
ns: SCRIPT
aliases: ["REGISTER_GAMEMODE_SCRIPT"]
confidence: rage.tools exe-ghidra-consensus
---
## _REGISTER_GAMEMODE_CALLBACK

```c
// 0x34A1259D3B92244B
void _REGISTER_GAMEMODE_CALLBACK(Any callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x03CD5730",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Takes one delegate; pushes it into a lock-free TLS-owned pool (+0x1608 freelist, bitsets) and hands it to a scheduler; only call is gamemodes.cs Method_4 passing this.func_11AB39. | blind second reading: _REGISTER_CALLBACK"
}
```
