---
ns: HUD
aliases: ["STAT_GET_BOOL_INDEXED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_LOCALIZED_TEXT_FROM_LABEL_WITH_ARG

```c
// 0x6A8A4B809BEC56D9
Any _CREATE_LOCALIZED_TEXT_FROM_LABEL_WITH_ARG(int flags, int text_hash, Any p2);
```

## Parameters
* **flags**:
* **text_hash**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x037588D0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Same localized-text construction as _CREATE_LOCALIZED_TEXT_WITH_ARGS; script wrappers call it as (0, hash, one-arg struct) where WITH_ARGS takes (0, hash, a, b), so it is the single-argument variant. | third blind reading agrees: _CREATE_LOCALIZED_TEXT_SINGLE_ARG"
}
```
