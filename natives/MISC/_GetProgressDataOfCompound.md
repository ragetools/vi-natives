---
ns: MISC
aliases: ["_GET_PROPERTY_DATA_OF_TERRITORY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PROGRESS_DATA_OF_COMPOUND

```c
// 0xF775795FF626DC2A
BOOL _GET_PROGRESS_DATA_OF_COMPOUND(Hash compound, Any* outData);
```

## Parameters
* **compound**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x03C0C150",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Compound record (142ace480) ints +0x28/+0x2c and flags +0x30 OR global 0x147bd1c98 copied to the out struct; always returns true. Callers test f_4 & 2 and f_8 & 32. Noun is a guess. | third blind reading agrees: _GET_PROGRESS_OF_COMPOUND"
}
```
