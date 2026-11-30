---
ns: NETWORK
confidence: rage.tools exe-ghidra-medium
---
## _NETWORK_SPAWN_CONFIG_SET_DISTANCE

```c
// 0x5A73D8FC1A9CBB6E
void _NETWORK_SPAWN_CONFIG_SET_DISTANCE(float distance);
```

## Parameters
* **distance**:

## Research
```json
{
 "rva": "0x04C157B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> spawn config +0x27958 when the config exists; the script sets it only when its field is > 0, beside _NETWORK_SPAWN_CONFIG_SET_VEHICLE and SET_GROUND_TO_ROOT_OFFSET; which distance is not identified.",
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> spawn config +0x27958 (config+0x18); the script sets it only when its field is > 0; which distance is not identified; sorts before SET_FLAGS"
}
```
