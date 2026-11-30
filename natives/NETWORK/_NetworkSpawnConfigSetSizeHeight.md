---
ns: NETWORK
aliases: ["_NETWORK_SPAWN_CONFIG_SET_RADIUS"]
confidence: rage.tools exe-ghidra-medium
---
## _NETWORK_SPAWN_CONFIG_SET_SIZE_HEIGHT

```c
// 0xE7D5CA98441B87C8
void _NETWORK_SPAWN_CONFIG_SET_SIZE_HEIGHT(float height);
```

## Parameters
* **height**:

## Research
```json
{
 "rva": "0x04C15AB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Writes the float to spawn config +0x28128, the z of the size vector at +0x28120 that 0x086F fills from a model's bounds (max-min) and 0x2C2F fills x/y; the script sets it only when > 0, right after 0x2C2F.",
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> spawn config +0x28128; the script sets it when > 0 right after 0x2C2F; which radius is not identified"
}
```
