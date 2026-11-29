---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_LOCALIZED_TEXT

```c
// 0x2383CE86E9D52467
Any _CREATE_LOCALIZED_TEXT(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x037589B0",
 "calls": 2864,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(table i32, labelHash, object[] args) -> text object: FUN_143758b00 -> FUN_143758cf0 resolves the table (FUN_143758d90 hash lookup) and FUN_143756db0 looks the label hash up in the string store DAT_148fdca48 with the substitution args; 1484 calls all (0, labelHash, args), results fed to _UILOG_PRINT_CACHED_OBJECTIVE; no bracket"
}
```
