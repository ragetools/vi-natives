---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_RESET

```c
// 0x948D6884F406F344
void _NETWORK_SPAWN_CONFIG_RESET();
```

## Research
```json
{
 "rva": "0x04C15770",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 141d20660 on spawn config +0x27940 (the whole config); the first of the three resets the script makes before configuring and starting a search"
}
```
