---
ns: SOCIALCLUB
confidence: rage.tools exe-behaviour-medium
---
## _SC_INBOX_RETRIEVE_MESSAGE_AT_INDEX

```c
// 0x5A8349804CB73DEB
BOOL _SC_INBOX_RETRIEVE_MESSAGE_AT_INDEX(int p0, int p1, Any* p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04C16950",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(feed hash, index, 136-byte out, bool) -> bool: index < count (+0x10), entry +8[index] available (143240180), 144c1bf80 copies the Guid, strings keyed title 0x72aad81d, body 0x8c255aa8, button 0x134a257d, footer 0x67bd5a47 (skipped when the bool is set), and the reward fields"
}
```
