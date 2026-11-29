---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _BLOCK_PED_CRIME_TYPE

```c
// 0x6943D1B100141A55
void _BLOCK_PED_CRIME_TYPE(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E82D00",
 "calls": 160,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, hash, bool): CPed (class 0x94821659) -> +0x9c component via FUN_144eda820 -> +0xfc list of up to 4 hashes; FUN_142367120 adds the hash when true and removes it when false; scripts switch up to 15 crime hashes (0x0BADC882, 0x6B981F4C...) on and off around SUPPRESS_CRIME_THIS_FRAME; whether the list blocks or ignores rests on call sites; between ARE_WITNESSES_ACTIVE and CLEAR_AREA"
}
```
