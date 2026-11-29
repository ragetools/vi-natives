---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_ADD_PROPERTY

```c
// 0xC0451B94F722C6BE
void _NETWORK_SPAWN_CONFIG_ADD_PROPERTY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C15610",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int property<26, bool) -> 143243d10 stores a byte at +0x30 + 16*property in spawn config +0x27940; the 2-argument twin of 0xB29A, after it in handler order"
}
```
