---
ns: LAW
confidence: rage.tools estimate low
---
## _ABSOLVE_PED_BY_JURISDICTION

```c
// 0xF617195306751EC8
void _ABSOLVE_PED_BY_JURISDICTION(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C04080",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_ABSOLVE_PED_BY_JURISDICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, jurisdiction hash, bool): 143c396e0 -> ped law component (140d01e10) -> 142dc2e50 adds (true) or removes (false) the hash in the set at +0xcc68; introprologue removes \"law\" 0x11CA4541 when it lifts the wanted cap and adds it back at cleanup; sorts before _ABSOLVE_PED_CRIMES; meaning of the set is a guess"
}
```
