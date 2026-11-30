---
ns: NETWORK
aliases: ["NETWORK_SPAWN_CONFIG_ADD_EXCLUSION_VOLUME"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _NETWORK_SHOW_STORE_UI

```c
// 0xEADE61AC0844F396
BOOL _NETWORK_SHOW_STORE_UI(int productHash);
```

## Parameters
* **productHash**:

## Return value

## Research
```json
{
 "rva": "0x04C15500",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(int) -> picks a string by 0 or 0xEA8A6B21 (14220ef80), needs a local user index < 4 and a non-empty string, then 143dcc900 issues a system UI request with it; returns whether it was issued; script boxes error 3 on false. | third blind reading agrees: _NETWORK_SHOW_PLATFORM_UI"
}
```
