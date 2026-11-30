---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRIGGER_ROBBERY_SITE_PED_REACTION

```c
// 0x8540D7475BA32A23
void _TRIGGER_ROBBERY_SITE_PED_REACTION(Hash site, Ped p1, Ped target, Hash reaction, float p4, BOOL p5);
```

## Parameters
* **site**:
* **p1**:
* **target**:
* **reaction**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x0446A870",
 "calls": 20,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "site by hash, 142dfde30 finds the site's ped entry and switches on reaction hash (0x4AB6D257, 0x104737C4...) writing ped component state +0x214; scripts pass (site, ped, null/target, hash, -1.0/0, 1) | third blind reading agrees: _TRIGGER_ROBBERY_SITE_PED_REACTION"
}
```
