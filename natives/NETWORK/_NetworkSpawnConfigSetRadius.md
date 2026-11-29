---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_SET_RADIUS

```c
// 0xE7D5CA98441B87C8
void _NETWORK_SPAWN_CONFIG_SET_RADIUS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15AB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> spawn config +0x28128; the script sets it when > 0 right after 0x2C2F; which radius is not identified"
}
```
