---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_SET_SEARCH_RADIUS

```c
// 0x2C2F8EDD73C80E8F
void _NETWORK_SPAWN_CONFIG_SET_SEARCH_RADIUS(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15B00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_SEARCH_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> writes the same value to spawn config +0x28120 and +0x28124 (a min/max pair); the script sets it when > 0"
}
```
