---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ITEM_COUNT_FOR_PED

```c
// 0xB6F2FCB5C3519AD7
void _SET_ITEM_COUNT_FOR_PED(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD7370",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_ITEM_COUNT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int, int) -> 144be29e0 -> 142ffc180: 140e34740(ped, create) component, 142fec7d0(comp, key, &value) stores a keyed int; shared passes two ints of a script record; SET_INPUT_EXCLUSIVE < x < 0x01FA; semantics guessed (estimate: loot table)"
}
```
