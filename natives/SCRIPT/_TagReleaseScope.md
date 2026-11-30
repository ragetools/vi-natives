---
ns: SCRIPT
aliases: ["_TERMINATE_LOCATION_REQUEST"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_RELEASE_SCOPE

```c
// 0xF4BD6D25E52E1D3E
BOOL _TAG_RELEASE_SCOPE(int scope);
```

## Parameters
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x03CD9660",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Called as release when a requested flag is set (if flag { f(handle); flag=false }); shares a callee with _TAG_REQUEST_SCOPE. Name guessed. | third blind reading agrees: _TAG_RELEASE_SCOPE"
}
```
