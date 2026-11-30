---
ns: DEBUG
aliases: ["_0x93ABE68735F453C8"]
confidence: rage.tools estimate low
---
## _SET_PRINT_LEVEL

```c
// 0x93ABE68735F453C8
void _SET_PRINT_LEVEL(int level);
```

## Parameters
* **level**:

## Research
```json
{
 "rva": "0x03CCFE30",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DEBUG::_SET_PRINT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores the int into a field (+0x28) of the debug print stream object 0x147450d20; follows PRINTSTRING; exact meaning of the field unknown"
}
```
