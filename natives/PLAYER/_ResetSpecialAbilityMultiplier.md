---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _RESET_SPECIAL_ABILITY_MULTIPLIER

```c
// 0xA124491FF5466661
void _RESET_SPECIAL_ABILITY_MULTIPLIER();
```

## Research
```json
{
 "rva": "0x04505DF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> FUN_144512dc0 writes 0 to DAT_149e24f14, the global that 0x7CFBFA5CE1F132D0 SET_SPECIAL_ABILITY_MULTIPLIER (handler 0x4508a50, FUN_14450fcf0) sets and FUN_1436aa160 reads; bankheistsetup calls it at cleanup beside the sibling player resets 0xEE166C178BAE6C3F/0xE5D63792B56C6889; the word rests on that neighbour name; conflicts with x26 low _RESTORE_PED_METER at 0x4505cd0"
}
```
