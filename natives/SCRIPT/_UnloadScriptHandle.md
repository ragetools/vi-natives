---
ns: SCRIPT
aliases: ["_UNREGISTER_INTERACTION_ASSIST"]
confidence: rage.tools estimate low
---
## _UNLOAD_SCRIPT_HANDLE

```c
// 0x4A921D6297615511
void _UNLOAD_SCRIPT_HANDLE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A410",
 "calls": 49,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_UNLOAD_SCRIPT_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53990: under lock 0x1478afb28 finds id in the sorted 0x130-byte table 0x149e44d98 and zeroes its +0x68 field; scripts call it on a stored id then clear that id and its flag."
}
```
