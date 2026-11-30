---
ns: DEBUG
aliases: ["PRINTVECTOR"]
confidence: rage.tools exe-ghidra-medium
---
## _PRINTVECTOR

```c
// 0xBF463411DC335470
void _PRINTVECTOR(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCFD70",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Writes the Vector3 with \"<%f, %f, %f>;\" into the debug print stream; follows PRINTINT"
}
```
