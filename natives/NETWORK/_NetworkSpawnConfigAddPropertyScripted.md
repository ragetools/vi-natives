---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_ADD_PROPERTY_SCRIPTED

```c
// 0xB29ADB63B686DF13
void _NETWORK_SPAWN_CONFIG_ADD_PROPERTY_SCRIPTED(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C155C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(int property<26, bool, float weight) -> 143243cd0 stores byte +0x1d0 and float +0x1d8, stride 0x18, assert 0xe56a2564 if >=26; the RDR2 guess name of the 3-argument property native; sorts before 0xC045 (PROPERTY_ < PROPERTY)"
}
```
