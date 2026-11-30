---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRIGGER_ROBBERY_SITE_ALARM

```c
// 0x458EBEB961382E0A
void _TRIGGER_ROBBERY_SITE_ALARM(Hash site, Ped p1);
```

## Parameters
* **site**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A810",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "site by hash, optional ped; propagates the ped to every other robbery site sharing the area id (+0x294/+0x2b8) via 142ddbff0; called when the player has a wanted level; effect name guessed | third blind reading agrees: _TRIGGER_ROBBERY_SITE_ALERT"
}
```
