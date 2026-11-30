---
ns: GRAPHICS
aliases: ["_REMOVE_MINIMAP_ROUTE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_MARKER

```c
// 0xAD5DE3C4D6CD6A2C
int _REMOVE_MARKER(int marker);
```

## Parameters
* **marker**:

## Return value

## Research
```json
{
 "rva": "0x03C110E0",
 "calls": 38,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Broadcasts a remove message (id 0x55) with the int id to every registered listener, always returns 1; call sites free stored ids next to REMOVE_BLIP in cleanups. | third blind reading agrees: _REMOVE_MARKER"
}
```
