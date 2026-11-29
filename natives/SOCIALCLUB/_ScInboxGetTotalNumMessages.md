---
ns: SOCIALCLUB
confidence: rage.tools exe-behaviour-medium
---
## _SC_INBOX_GET_TOTAL_NUM_MESSAGES

```c
// 0x6EDBDCC629CCFFFE
unsigned int _SC_INBOX_GET_TOTAL_NUM_MESSAGES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C166D0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(feed hash) -> u16 +0x10 of the feed record, the bound 0x5A83 checks its index against; scripts loop 0..count calling 0x5A83; GTA V vocabulary SC_INBOX_GET_TOTAL_NUM_MESSAGES (the GTA V native takes no feed)"
}
```
