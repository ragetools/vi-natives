---
ns: NETWORK
aliases: ["_NETWORK_SPAWN_CONFIG_SET_SEARCH_RADIUS"]
confidence: rage.tools exe-ghidra-medium
---
## _NETWORK_SPAWN_CONFIG_SET_SIZE_WIDTH

```c
// 0x2C2F8EDD73C80E8F
void _NETWORK_SPAWN_CONFIG_SET_SIZE_WIDTH(float width);
```

## Parameters
* **width**:

## Research
```json
{
 "rva": "0x04C15B00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Writes the same float to spawn config +0x28120 and +0x28124 (x and y of the size vector 0x086F fills from model bounds; 0xE7D5 sets z); the script sets it only when > 0.",
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_SEARCH_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> writes the same value to spawn config +0x28120 and +0x28124 (a min/max pair); the script sets it when > 0"
}
```
