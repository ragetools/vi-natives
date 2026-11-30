---
ns: ENTITY
aliases: ["_GET_LEFTOVER_LOOT_CASH"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_LEFTOVER_LOOT_CASH_AMOUNT

```c
// 0xFAEE8DE190FD4A1A
int _GET_LEFTOVER_LOOT_CASH_AMOUNT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E866B0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "entity -> component (144fa4e80, shared with item-use natives) int +0x1f0, -1 when absent; atmmugging adds/subtracts an amount, clamps and writes back with ENTITY._SET_LOOT_CASH_AMOUNT. Window GET_KEY_FOR_ENTITY_IN_ROOM..GET_LENGTH rules out GET_LOOT_CASH_AMOUNT.",
 "estimate": "MISC::_GET_LEFTOVER_LOOT_CASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity -> component 144fa4e80 +0x1f0 int (-1 none); atmmugging adds an amount and writes back with 0xBBBABB26 beside SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT; must sort before GET_LENGTH_OF_LITERAL_STRING, so GET_LOOT_ cannot be used"
}
```
