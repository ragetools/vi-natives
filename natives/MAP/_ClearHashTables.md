---
ns: MAP
aliases: ["CLEAR_HAZARDS"]
confidence: rage.tools estimate low
---
## _CLEAR_HASH_TABLES

```c
// 0x02D2C54BC7F55EA8
void _CLEAR_HASH_TABLES();
```

## Research
```json
{
 "rva": "0x0445CE10",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MAP::_CLEAR_HASH_TABLES",
 "estimate_confidence": "low",
 "estimate_evidence": "unless 142b3ba90 is set, marks every slot of two hash maps (147bd87e0, 147bd87f0, 0x390-byte groups) empty and zeroes the counts; one call in a shared.cs cleanup method"
}
```
