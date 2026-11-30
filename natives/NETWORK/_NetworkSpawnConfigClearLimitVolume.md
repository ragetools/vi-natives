---
ns: NETWORK
aliases: ["_NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUMES"]
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUME

```c
// 0x075D4E7737AA2C14
void _NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUME();
```

## Research
```json
{
 "rva": "0x04C15730",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_CLEAR_LIMIT_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> if the spawn config exists, destroys the object at config +0x28110 and sets +0x28118 = 0xff00; called right after _NETWORK_SPAWN_CONFIG_RESET and _NETWORK_SPAWN_POINTS_CLEAR before a new search."
}
```
