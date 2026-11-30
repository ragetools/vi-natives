---
ns: PED
aliases: ["_PED_STOP_ALL_REACTIONS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _PED_UNREGISTER_THIS_SCRIPT

```c
// 0xF686A9B23F1B97C5
void _PED_UNREGISTER_THIS_SCRIPT(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3270",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Removes one entry keyed by the current script/thread id from a per-ped hash table; used in ped reset blocks next to config flag clears. Noun guessed. | third blind reading agrees: _PED_UNREGISTER_SCRIPT_DATA"
}
```
