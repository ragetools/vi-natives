---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUMES

```c
// 0x075D4E7737AA2C14
void _NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUMES();
```

## Research
```json
{
 "rva": "0x04C15730",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 145aad680 on spawn config +0x28108, the list 0x80B8 adds volumes to; called with 0x948D and 0xF0DF before each new search; the role of that list is not identified"
}
```
