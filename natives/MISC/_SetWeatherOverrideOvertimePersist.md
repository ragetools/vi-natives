---
ns: MISC
aliases: ["SET_WEATHER_TYPE_OVERTIME_PERSIST"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_WEATHER_OVERRIDE_OVERTIME_PERSIST

```c
// 0xB271E5BC174BBA1F
void _SET_WEATHER_OVERRIDE_OVERTIME_PERSIST(Hash weatherType, float time, float duration);
```

## Parameters
* **weatherType**:
* **time**:
* **duration**:

## Research
```json
{
 "rva": "0x03E92070",
 "calls": 54,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Maps the hash to a weather index and sets the override target over the given time with persist flag 1, storing the third float at 0x14ab461c0; scripts pass (\"am_clear\", 60, 60) after unfreezing weather. Must sort before SET_WEATHER_TYPE.",
 "estimate": "MISC::SET_WEATHER_TYPE_OVERTIME_PERSIST",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (weather hash, transition time, float): FUN_141cd5210 maps the hash to a weather index, FUN_142370eb0(idx, t, 1) sets the override target with persist flag 1 (DAT_14ab461b0..c5), FUN_142372260 stores the second float (DAT_14ab461c0); scripts pair it with CLEAR_WEATHER_TYPE_PERSIST; GTA V name, not taken, and SET_WEATHER_TYPE_ sorts before SET_WEATHER_TYPE, so it fits between SET_CU"
}
```
