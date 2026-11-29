---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DOES_KIT_EXIST

```c
// 0xE1E167B6AC1CD34E
BOOL _DOES_KIT_EXIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83CF0",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(byte db, hash) -> 140065fb0 lookup in table DAT_14ab566c0 + db*0x30 (0x58-byte records) != 0; scripts call (0, hash) on each IncludedKit hash returned by 0x417D; same manager 145c7c9d0 holds the outfit tables; the noun kit comes from the word-search type names ItemKitData/IncludedKit"
}
```
