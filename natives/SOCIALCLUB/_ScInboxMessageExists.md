---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-consensus
---
## _SC_INBOX_MESSAGE_EXISTS

```c
// 0x73F81ED2B2C0D074
BOOL _SC_INBOX_MESSAGE_EXISTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C167D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143240140: finds the message by Guid, checks its feed and the availability/flag masks (+0x75c) and child messages; one caller breaks out when a non-empty Guid fails it. | blind second reading: _SC_INBOX_MESSAGE_IS_READ"
}
```
