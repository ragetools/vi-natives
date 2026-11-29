---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_SET_LIMIT_VOLUME

```c
// 0x80B8CBB6ACCA7A53
void _NETWORK_SPAWN_CONFIG_SET_LIMIT_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15A10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_LIMIT_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume) -> volume entry (class 0x2a72c62b, byte +0x10 = 1) added by 143242b20 to spawn config +0x28108, the list 0x075D clears; the script passes its last config field; the role of the list is guessed"
}
```
