---
ns: MISC
aliases: ["_GET_TABLE_ENTRY_LIST"]
confidence: rage.tools estimate low
---
## _GET_TEXT_THREAD_PARTICIPANTS

```c
// 0xE6730FDAA0BDEE03
Entity _GET_TEXT_THREAD_PARTICIPANTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD35A0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_TEXT_THREAD_PARTICIPANTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(key) -> span {ptr, count, stride 4} from the 0x190-byte map at DAT_1492dfb80+0x78/+0x80; key is field f_8 of a 0x8368 record; scripts compare elements with Hash(\"raul\") and the partner character hash."
}
```
