---
ns: SCRIPT
aliases: ["GET_NUMBER_OF_STREAMING_REQUESTS"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_LOADED_ROBBERY_SITE_COUNT

```c
// 0x5E5F5D677AF55278
unsigned int _GET_LOADED_ROBBERY_SITE_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x04469040",
 "calls": 14,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "145f17ff0 returns DAT_14ab76970, the count of the active robbery-site list DAT_14ab767f0; scripts loop index < count with 0x28615A54F6695440",
 "scripthook_vi_guess": "GET_NUMBER_OF_STREAMING_REQUESTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
